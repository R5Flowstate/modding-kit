// The mod system calls <VM prefix>_<mod id with '.' as '_'>_ModInit.
global function CodeCallback_R5Flowstate_ServerWelcome_ModInit

struct
{
	bool hooked = false
	table<entity, bool> greeted
} file

void function CodeCallback_R5Flowstate_ServerWelcome_ModInit()
{
	if ( file.hooked )
		return
	file.hooked = true

	AddCallback_OnPlayerRespawned( ServerWelcome_OnPlayerRespawned )
	AddCallback_OnClientDisconnected( ServerWelcome_OnClientDisconnected )
	printt( "[ServerWelcome] loaded" )
}

void function ServerWelcome_OnPlayerRespawned( entity player )
{
	if ( !IsValid( player ) || player.IsBot() || player in file.greeted )
		return
	file.greeted[ player ] <- true

	string text = GetConVarString( "r5f_welcome_text" )
	if ( text == "" )
		return

	LocalSplashMsg( player, text, GetConVarFloat( "r5f_welcome_seconds" ) )
}

void function ServerWelcome_OnClientDisconnected( entity player )
{
	if ( player in file.greeted )
		delete file.greeted[ player ]
}
