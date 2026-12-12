Scriptname QuestSpellAdd extends Quest  

Spell property Questspell auto
Spell property OnOffPower auto
Actor Player

Event onInit()
	Player = Game.GetPlayer()
	gotostate("addspell")
endEvent

state addspell
	Event OnBeginState()
		Player.addSpell(Questspell, false)
		Player.addSpell(OnOffPower, false)
	endEvent
endState
