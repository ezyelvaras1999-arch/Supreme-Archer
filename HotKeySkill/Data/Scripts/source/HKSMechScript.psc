scriptName HKSMechScript extends activemagiceffect


Idle Property SkilldleA  auto
Idle Property SkilldleB auto
Idle Property SkilldleC  auto
Idle Property SkilldleD auto
Idle Property SkilldleE  auto
Idle Property SkilldleSP auto
GlobalVariable Property CancleON  auto
GlobalVariable Property CooltimeSkillA  auto
GlobalVariable Property CooltimeSkillB  auto
GlobalVariable Property CooltimeSkillC  auto
GlobalVariable Property CooltimeSkillD  auto
GlobalVariable Property CooltimeSkillE  auto
GlobalVariable Property CooltimeSkillSP  auto
HKSConfigScript Property HKSKey Auto
actor Player


Event OnEffectStart(Actor akTarget, Actor akCaster)
	Player = Game.GetPlayer()
	RegisterForKey(HKSKey.Skill1Key)
	RegisterForKey(HKSKey.Skill2Key)
	RegisterForKey(HKSKey.Skill3Key)
	RegisterForKey(HKSKey.Skill4Key)
	RegisterForKey(HKSKey.Skill5Key)
	RegisterForKey(HKSKey.SkillSPKey)
	RegisterForAnimationEvent(Player, "HKSWinStart")
	RegisterForAnimationEvent(Player, "HKSWinEnd")
	RegisterForAnimationEvent(Player, "IdleStop")
	RegisterForMenu("MessageBoxMenu")
EndEvent


Event OnEffectFinish(Actor akTarget, Actor akCaster)
	UnRegisterForKey(HKSKey.Skill1Key)
	UnRegisterForKey(HKSKey.Skill2Key)
	UnRegisterForKey(HKSKey.Skill3Key)
	UnRegisterForKey(HKSKey.Skill4Key)
	UnRegisterForKey(HKSKey.Skill5Key)
	UnRegisterForKey(HKSKey.SkillSPKey)
	UnRegisterForAnimationEvent(Player, "HKSWinStart")
	UnRegisterForAnimationEvent(Player, "HKSWinEnd")
	UnRegisterForAnimationEvent(Player, "IdleStop")
	UnRegisterForMenu("MessageBoxMenu")
	Player = none
EndEvent


Event OnKeyDown(int keyCode)
	If (CancleON.GetValue()) == 0 && !UI.IsMenuOpen("Dialogue Menu") && !Utility.IsInMenuMode()
		If keyCode == HKSKey.Skill1Key
			if CooltimeSkillA.GetValue() == 0
				Debug.SendAnimationEvent(Player, "IdleStop") 
				Player.PlayIdle(SkilldleA)
			endif
		endif
		If keyCode == HKSKey.Skill2Key
			if CooltimeSkillB.GetValue() == 0
				Debug.SendAnimationEvent(Player, "IdleStop")
				Player.PlayIdle(SkilldleB)
			endif
		EndIf
		If keyCode == HKSKey.Skill3Key
			if CooltimeSkillC.GetValue() == 0
				Debug.SendAnimationEvent(Player, "IdleStop")
				Player.PlayIdle(SkilldleC)
			endif
		endif
		If keyCode == HKSKey.Skill4Key
			if CooltimeSkillD.GetValue() == 0
				Debug.SendAnimationEvent(Player, "IdleStop")
				Player.PlayIdle(SkilldleD)
			endif
		endif
		If keyCode == HKSKey.Skill5Key
			if CooltimeSkillE.GetValue() == 0
				Debug.SendAnimationEvent(Player, "IdleStop")
				Player.PlayIdle(SkilldleE)
			endif
		endif
		If keyCode == HKSKey.SkillSPKey
			if CooltimeSkillSP.GetValue() == 0
				Debug.SendAnimationEvent(Player, "IdleStop")
				Player.PlayIdle(SkilldleSP)
			endif
		Endif
	Endif
EndEvent


Event OnAnimationEvent(ObjectReference akSource, string asEventName)
		if asEventName == "HKSWinStart"
			CancleON.SetValue(1)
		Endif
		if asEventName == "HKSWinEnd" || asEventName == "IdleStop"
			CancleON.SetValue(0)
		Endif
endEvent



Event OnMenuClose(String MenuName)
	If MenuName == "MessageBoxMenu"
		RegisterForKey(HKSKey.Skill1Key)
		RegisterForKey(HKSKey.Skill2Key)
		RegisterForKey(HKSKey.Skill3Key)
		RegisterForKey(HKSKey.Skill4Key)
		RegisterForKey(HKSKey.Skill5Key)
		RegisterForKey(HKSKey.SkillSPKey)
	EndIf
EndEvent
