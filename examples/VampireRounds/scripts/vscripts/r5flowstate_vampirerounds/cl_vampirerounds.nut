global function R5Flowstate_VampireRounds__PrintPlayerDeath

struct
{
	bool announced = false
} file

// Wraps the kill feed line: the weapon turns blood red and the victim reads as drained.
void function R5Flowstate_VampireRounds__PrintPlayerDeath(
	void functionref( string, asset, string, asset, string, ObitRankBadgeInfo, vector = 0, vector = 0, vector = 0, bool = 0, int = 0, asset = 0, float = 0 ) orig,
	string attackerString, asset weaponIcon, string weaponDisplayName, asset modifierIcon, string victimString,
	ObitRankBadgeInfo badgeInfo, vector attackerColor, vector victimColor, vector weaponColor, bool tempIsMainWeapon, int obitFlags,
	asset killContextIcon, float killContextIconWidth )
{
	if ( !file.announced )
	{
		file.announced = true
		printt( "[VAMPIRE] client wrap live: " + attackerString + " drained " + victimString )
	}

	orig( attackerString, weaponIcon, weaponDisplayName, modifierIcon, victimString + " (drained)", badgeInfo,
		attackerColor, victimColor, <220, 30, 50>, tempIsMainWeapon, obitFlags, killContextIcon, killContextIconWidth )
}
