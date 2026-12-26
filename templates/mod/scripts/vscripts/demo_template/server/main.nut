global function CodeCallback_Demo_Template_ModInit

const string SAMPLE_FILE = "state.json"

void function OnPing( array<string> args )
{
	table state = Flowstate_LoadJSONFile( FLOWSTATE_MOD_ID, SAMPLE_FILE )
	int count = 0
	if ( "count" in state )
		count = expect int( state["count"] )
	count++
	table nextState = {}
	nextState["count"] <- count
	Flowstate_SaveJSONFile( FLOWSTATE_MOD_ID, SAMPLE_FILE, nextState )
	printt( "[Demo.Template] pong #" + string( count ) )
}

void function OnHello( entity player, array<string> args )
{
	Flowstate_ChatPrint( player, "Hello from Demo.Template" )
}

void function CodeCallback_Demo_Template_ModInit()
{
	Flowstate_AddConCommand( "demo_template_ping", OnPing, "Increment the JSON counter and print pong" )
	Flowstate_AddChatCommand( "demo_template_hello", OnHello, "Say hello from this mod" )
#if HAS_SELF
	printt( "[Demo.Template] loaded with constants" )
#else
	printt( "[Demo.Template] loaded" )
#endif
}
