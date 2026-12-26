#include "cafe_plugin.h"

int32_t cafe_plugin_init(void)
{
	return CAFE_OK;
}

/* wasm links every callback, so define the ones you do not use. */
int32_t cafe_plugin_shutdown(void) { return CAFE_OK; }
int32_t cafe_on_level_init(void) { return CAFE_OK; }
int32_t cafe_on_level_shutdown(void) { return CAFE_OK; }
int32_t cafe_on_frame(void) { return CAFE_OK; }
int32_t cafe_on_client_connect(int32_t slot) { return 1; }
int32_t cafe_on_client_disconnect(int32_t slot) { return CAFE_OK; }
int32_t cafe_on_chat(int32_t slot, int32_t teamOnly) { return 1; }
int32_t cafe_on_usercmd(int32_t slot) { return CAFE_OK; }
int32_t cafe_on_net(int32_t slot) { return CAFE_OK; }
int32_t cafe_on_native(int32_t vm, int32_t fnId) { return CAFE_OK; }
int32_t cafe_on_command(int32_t cmdId) { return CAFE_OK; }
int32_t cafe_on_timer(int32_t id) { return CAFE_OK; }
int32_t cafe_on_http(int32_t id, int32_t status, int32_t bodyLen) { return CAFE_OK; }

CAFE_NATIVE_ENTRY()
