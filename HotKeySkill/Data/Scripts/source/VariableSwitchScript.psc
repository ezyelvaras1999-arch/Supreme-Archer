Scriptname VariableSwitchScript extends ActiveMagicEffect




GlobalVariable Property Variable  auto




Event OnEffectStart(Actor akTarget, Actor akCaster)
	Variable.SetValue(1)
endEvent

Event OnEffectFinish(Actor akTarget, Actor akCaster)
	Variable.SetValue(0)
endEvent


