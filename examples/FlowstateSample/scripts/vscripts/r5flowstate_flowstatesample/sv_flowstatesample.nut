global function CodeCallback_R5Flowstate_FlowstateSample_ModInit

struct
{
	bool started = false
	int playersJoined = 0
	int votesYes = 0
	int votesNo = 0
	table<entity, bool> asked
} file

void function CodeCallback_R5Flowstate_FlowstateSample_ModInit()
{
	if ( file.started )
		return
	file.started = true

	AddCallback_OnPlayerRespawned( FlowstateSample_OnPlayerRespawned )
	AddCallback_OnClientDisconnected( FlowstateSample_OnClientDisconnected )
	Flowstate_AddChatCommand( "stats", FlowstateSample_OnStats, "Show sample server stats" )
	printt( "[FlowstateSample] loaded" )
}

void function FlowstateSample_OnPlayerRespawned( entity player )
{
	if ( !IsValid( player ) || player.IsBot() || player in file.asked )
		return
	file.asked[ player ] <- true
	file.playersJoined++

	if ( GetConVarString( "fs_sample_join_poll" ) == "0" )
		return

	string question = GetConVarString( "fs_sample_poll_question" )
	if ( question == "" || question.len() > 128 )
		return

	float duration = GetConVarFloat( "fs_sample_poll_seconds" )
	if ( duration < 0.5 || duration > 60.0 )
		duration = 15.0

	Flowstate_CreatePoll( player, question, [ "Ready", "Not yet" ], duration, FlowstateSample_OnPollAnswer )
}

void function FlowstateSample_OnPollAnswer( entity player, int option )
{
	if ( option == 0 )
	{
		file.votesYes++
		Flowstate_ChatPrint( player, "Have fun!" )
	}
	else if ( option == 1 )
	{
		file.votesNo++
		Flowstate_ChatPrint( player, "Take your time." )
	}
}

void function FlowstateSample_OnStats( entity player, array<string> args )
{
	string text = "Players: " + string( file.playersJoined )
		+ " | Ready: " + string( file.votesYes )
		+ " | Not yet: " + string( file.votesNo )
	Flowstate_ChatPrint( player, text )
}

void function FlowstateSample_OnClientDisconnected( entity player )
{
	if ( player in file.asked )
		delete file.asked[ player ]
}
