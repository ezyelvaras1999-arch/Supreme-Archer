Scriptname HKSConfigScript extends SKI_ConfigBase  Conditional

Event OnGameReload()
	parent.OnGameReload()
EndEvent

event OnConfigInit()
	PageReset()
endevent

Function PageReset()
	Pages = new string[1]
	Pages[0] = "KeyConfig"
EndFunction

event OnPageReset(string page)

	If Page == ("")
	
		DisplayHKSPage()
		
	elseif Page == ("KeyConfig")
		UnloadCustomContent()
		SetCursorFillMode(TOP_TO_BOTTOM)
		SetCursorPosition(0)
		OID_Skill1Key = AddKeyMapOption("FirstSkillKey", Skill1Key)
		OID_Skill2Key = AddKeyMapOption("SecondSkillKey", Skill2Key)
		OID_Skill3Key = AddKeyMapOption("ThirdSkillKey", Skill3Key)
		OID_Skill4Key = AddKeyMapOption("FourthSkillKey", Skill4Key)
		OID_Skill5Key = AddKeyMapOption("FifthSkillKey", Skill5Key)
		OID_SkillSPKey = AddKeyMapOption("SpecialSkillKey", SkillSPKey)
	endif
	
EndEvent

event OnOptionKeyMapChange(int option, int keyCode, string conflictControl, string conflictName)
	bool continue = true
	string msg
	
	if conflictControl != ""
		if conflictName != ""
			msg = "This key is already mapped to:\n'" + conflictControl + "'\n(" + conflictName + ")\n\nAre you sure you want to continue?"
		else
			msg = "This key is already mapped to:\n'" + conflictControl + "'\n\nAre you sure you want to continue?"
		endIf
		continue = ShowMessage(msg, true, "Yes", "No")
	endIf
	; Set allowed key change
	if continue
		if option == OID_Skill1Key
			if keyCode == 87
				Skill1Key = 257
				SetKeymapOptionValue(option, 257)
			elseif keyCode == 88
				Skill1Key = 258
				SetKeymapOptionValue(option, 258)
			else
				Skill1Key = keyCode
				SetKeymapOptionValue(option, keyCode)
			endif
		endIf
		if option == OID_Skill2Key
			if keyCode == 87
				Skill2Key = 257
				SetKeymapOptionValue(option, 257)
			elseif keyCode == 88
				Skill2Key = 258
				SetKeymapOptionValue(option, 258)
			else
				Skill2Key = keyCode
				SetKeymapOptionValue(option, keyCode)
			endif
		endIf
		if option == OID_Skill3Key
			if keyCode == 87
				Skill3Key = 257
				SetKeymapOptionValue(option, 257)
			elseif keyCode == 88
				Skill3Key = 258
				SetKeymapOptionValue(option, 258)
			else
				Skill3Key = keyCode
				SetKeymapOptionValue(option, keyCode)
			endif
		endIf
		if option == OID_Skill4Key
			if keyCode == 87
				Skill4Key = 257
				SetKeymapOptionValue(option, 257)
			elseif keyCode == 88
				Skill4Key = 258
				SetKeymapOptionValue(option, 258)
			else
				Skill4Key = keyCode
				SetKeymapOptionValue(option, keyCode)
			endif
		endIf
		if option == OID_Skill5Key
			if keyCode == 87
				Skill5Key = 257
				SetKeymapOptionValue(option, 257)
			elseif keyCode == 88
				Skill5Key = 258
				SetKeymapOptionValue(option, 258)
			else
				Skill5Key = keyCode
				SetKeymapOptionValue(option, keyCode)
			endif
		endIf
		if option == OID_SkillSPKey
			if keyCode == 87
				SkillSPKey = 257
				SetKeymapOptionValue(option, 257)
			elseif keyCode == 88
				SkillSPKey = 258
				SetKeymapOptionValue(option, 258)
			else
				SkillSPKey = keyCode
				SetKeymapOptionValue(option, keyCode)
			endif
		endIf
	endIf
	debug.messagebox("Done")
endEvent

Event OnOptionSelect(Int Option)
	If (option == OID_Skill1Key)
		Skill1Key = 18; default value
		SetKeymapOptionValue(OID_Skill1Key, Skill1Key)
	endif
	If (option == OID_Skill2Key)
		Skill2Key = 2
		SetKeymapOptionValue(OID_Skill2Key, Skill2Key)
	endif
	If (option == OID_Skill3Key)
		Skill3Key = 3
		SetKeymapOptionValue(OID_Skill3Key, Skill3Key)
	endif
	If (option == OID_Skill4Key)
		Skill4Key = 4
		SetKeymapOptionValue(OID_Skill4Key, Skill4Key)
	endif
	If (option == OID_Skill5Key)
		Skill5Key = 5
		SetKeymapOptionValue(OID_Skill5Key, Skill5Key)
	endif
	If (option == OID_SkillSPKey)
		SkillSPKey = 6
		SetKeymapOptionValue(OID_SkillSPKey, SkillSPKey)
	endif
endevent

Function DisplayHKSPage()
	UnloadCustomContent()
	LoadCustomContent("HotKeySkill/HKSPage.dds", 120, 0)
EndFunction


int OID_Skill1Key
int OID_Skill2Key
int OID_Skill3Key
int OID_Skill4Key
int OID_Skill5Key
int OID_SkillSPKey

Int Property Skill1Key = 888 Auto hidden
Int Property Skill2Key = 888 Auto hidden
Int Property Skill3Key = 888 Auto hidden
Int Property Skill4Key = 888 Auto hidden
Int Property Skill5Key = 888 Auto hidden
Int Property SkillSPKey = 888 Auto hidden