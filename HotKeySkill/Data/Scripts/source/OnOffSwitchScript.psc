scriptName OnOffSwitchScript extends activemagiceffect



Spell property PassiveSP1 auto
Spell property PassiveSP2 auto
Spell property PassiveSP3 auto
actor Player



Event OnEffectStart(Actor akTarget, Actor akCaster)
	Player = Game.GetPlayer()
	if !(Player.HasSpell(PassiveSP1)) && !(Player.HasSpell(PassiveSP2)) && !(Player.HasSpell(PassiveSP3))
		Player.addSpell(PassiveSP1, false)
		Player.addSpell(PassiveSP2, false)
		Player.addSpell(PassiveSP3, false)
		debug.messagebox("On!")
	elseif (Player.HasSpell(PassiveSP1)) || (Player.HasSpell(PassiveSP2)) || (Player.HasSpell(PassiveSP3))
		Player.removeSpell(PassiveSP1)
		Player.removeSpell(PassiveSP2)
		Player.removeSpell(PassiveSP3)
		debug.messagebox("Off!")
	endif
EndEvent

Event OnEffectFinish(Actor akTarget, Actor akCaster)
	Player = none
EndEvent
