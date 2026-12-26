global function R5Flowstate_VampireRounds__DamagePlayerOrNPC

struct
{
	int announced = 0
} file

// Wraps the game's damage callback. The game takes the shield share out of the
// damage inside the callback, so the drain counts the shield it broke plus the
// health damage that is left to land.
void function R5Flowstate_VampireRounds__DamagePlayerOrNPC( void functionref( entity, var ) orig, entity ent, var damageInfo )
{
	int shieldBefore = ent.GetShieldHealth()
	orig( ent, damageInfo )

	entity attacker = DamageInfo_GetAttacker( damageInfo )
	if ( !IsValid( attacker ) || !attacker.IsPlayer() || !IsAlive( attacker ) || attacker == ent )
		return

	float dealt = DamageInfo_GetDamage( damageInfo ) + maxint( 0, shieldBefore - ent.GetShieldHealth() )
	int drained = int( dealt * GetConVarFloat( "r5f_vampire_lifesteal" ) + 0.5 )
	if ( drained <= 0 )
		return

	int toHealth = minint( drained, attacker.GetMaxHealth() - attacker.GetHealth() )
	if ( toHealth > 0 )
		attacker.SetHealth( attacker.GetHealth() + toHealth )

	int toShield = minint( drained - toHealth, attacker.GetShieldHealthMax() - attacker.GetShieldHealth() )
	if ( toShield > 0 )
		attacker.SetShieldHealth( attacker.GetShieldHealth() + toShield )

	if ( file.announced < 5 )
	{
		file.announced++
		printt( "[VAMPIRE] " + attacker.GetPlayerName() + " dealt " + dealt + ", drained " + drained + " (+" + toHealth + " hp, +" + maxint( toShield, 0 ) + " shield)" )
	}
}
