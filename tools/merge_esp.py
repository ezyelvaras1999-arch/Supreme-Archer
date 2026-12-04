# Junta BashToMcoPA.esp + MHWbow.esp + Bow Charge Plus.esp num unico SupremeArcher.esp (formato Skyrim LE, versao de registo 43).
# Uso: python merge_esp.py <BashToMcoPA.esp> <MHWbow.esp> <"Bow Charge Plus.esp"> <saida.esp>
import struct, zlib, sys, collections

def read(path):
    d = open(path, 'rb').read()
    hsz = struct.unpack('<I', d[4:8])[0]
    masters, o = [], 24
    while o < 24 + hsz:
        t = d[o:o+4]; l = struct.unpack('<H', d[o+4:o+6])[0]
        if t == b'MAST': masters.append(d[o+6:o+6+l].rstrip(b'\0').decode())
        o += 6 + l
    out = []
    def walk(off, end):
        while off < end:
            t = d[off:off+4]; s = struct.unpack('<I', d[off+4:off+8])[0]
            if t == b'GRUP':
                walk(off + 24, off + s); off += s; continue
            fl, fid = struct.unpack('<II', d[off+8:off+16])
            body = d[off+24:off+24+s]
            if fl & 0x40000: body = zlib.decompress(body[4:])
            out.append((t, fid, fl & ~0x40000, body)); off += 24 + s
    walk(24 + hsz, len(d))
    return masters, out

def split(body):
    o, r = 0, []
    while o < len(body):
        t = body[o:o+4]; l = struct.unpack('<H', body[o+4:o+6])[0]
        r.append((t, body[o+6:o+6+l])); o += 6 + l
    return r

def sub(t, d): return t + struct.pack('<H', len(d)) + d
def z(s): return s.encode('cp1252') + b'\0'

NEW = 1  # indice do proprio plugin (so ha 1 master: Skyrim.esm)

def build(bash, mhw, bcp, outp):
    # tabelas de renumeracao: (indice_origem, local_origem) -> local_novo
    srcs = []
    for name, path, off in (('Bash', bash, None), ('MHW', mhw, 0), ('BCP', bcp, 0x100)):
        masters, recs = read(path)
        srcs.append((name, masters, recs))
    # No Skyrim, um indice >= numero de masters significa "este mesmo plugin" (mesmo que sobre de masters removidos).
    def own_ids(name):
        n = len(dict((s[0], s) for s in srcs)[name][1])   # numero de masters da origem
        recs = dict((s[0], s) for s in srcs)[name][2]
        return n, {f & 0xFFFFFF for (_, f, _, _) in recs if (f >> 24) >= n}
    nB, ownB = own_ids('Bash'); nM, ownM = own_ids('MHW'); nC, ownC = own_ids('BCP')
    bash_map = {l: 0xA00 + (l & 0xFF) for l in ownB}
    mhw_map = {l: l for l in ownM}
    bcp_map = {l: l + 0x100 for l in ownC}
    allnew = list(bash_map.values()) + list(mhw_map.values()) + list(bcp_map.values())
    assert len(allnew) == len(set(allnew)), 'colisao de FormIDs'
    # (indice -> tabela). MHW tem o Bash como master no indice 1.
    def resolve(name, hi):
        if name == 'Bash': return bash_map if hi >= nB else None
        if name == 'BCP': return bcp_map if hi >= nC else None
        if hi == 1: return bash_map
        return mhw_map if hi >= nM else None
    stats = collections.Counter(); dangling = collections.Counter()
    def remap(name, rtype, body):
        out = bytearray()
        for t, d in split(body):
            if t != b'EDID' and len(d) >= 4:
                b = bytearray(d); step = 1 if t == b'VMAD' else 4; j = 0
                while j + 4 <= len(b):
                    v = struct.unpack_from('<I', b, j)[0]; hi, lo = v >> 24, v & 0xFFFFFF
                    tab = resolve(name, hi) if hi else None
                    if tab is not None and lo in tab:
                        struct.pack_into('<I', b, j, (NEW << 24) | tab[lo]); stats[name] += 1; j += 4
                    else:
                        if tab is not None and 0x800 <= lo < 0x1000 and step == 4: dangling[(name, t.decode(), hex(v))] += 1
                        j += step
                d = bytes(b)
            out += sub(t, d)
        return bytes(out)
    tables = {'Bash': None, 'MHW': None, 'BCP': None}
    srcs = [(n, None, None, m, r) for (n, m, r) in srcs]
    merged = collections.OrderedDict()
    names = {}
    for name, own_idx, off, masters, recs in srcs:
        for t, fid, fl, body in recs:
            hi, lo = fid >> 24, fid & 0xFFFFFF
            if hi == 0:   # override de registo vanilla: mantem o FormID
                nf = fid
            else:
                nf = (NEW << 24) | resolve(name, hi)[lo]
            nb = remap(name, t, body)
            merged.setdefault(t, []).append((nf, fl, nb, name))
    # grupos
    groups = []; total = 0
    for t, lst in merged.items():
        body = b''
        for nf, fl, nb, name in lst:
            body += t + struct.pack('<IIIIHH', len(nb), fl & ~0x200 if False else fl, nf, 0, 43, 0) + nb; total += 1
        groups.append(b'GRUP' + struct.pack('<I', len(body) + 24) + t + struct.pack('<IHHI', 0, 0, 0, 0) + body)
    nxt = 0xB00
    hedr = struct.pack('<fII', 1.7, total, nxt)
    th = b''.join([sub(b'HEDR', hedr), sub(b'CNAM', z('Supreme Archer')), sub(b'SNAM', z('Supreme Archer - backport LE de BashToMcoPA + MHW bow + Bow Charge Plus')), sub(b'MAST', z('Skyrim.esm')), sub(b'DATA', b'\0' * 8)])
    tes4 = b'TES4' + struct.pack('<IIIIHH', len(th), 0, 0, 0, 43, 0) + th
    open(outp, 'wb').write(tes4 + b''.join(groups))
    print('registos:', total, '| referencias renumeradas:', dict(stats))
    print('mapa Bash:', {hex(k): hex(v) for k, v in bash_map.items()})
    print('MHW locais:', hex(min(mhw_map)), '-', hex(max(mhw_map)), '| BCP:', hex(min(bcp_map.values())), '-', hex(max(bcp_map.values())))
    print('referencias suspeitas (apontam para ID proprio inexistente):', dict(dangling) or 'nenhuma')

if __name__ == '__main__':
    build(*sys.argv[1:5])
