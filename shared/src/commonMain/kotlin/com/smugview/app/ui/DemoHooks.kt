package com.smugview.app.ui

/**
 * Store-screenshot hooks for the iOS CI job (`.github/workflows/ios-store-screenshots.yml`): the simulator cannot tap, so the job asks the
 * app to open one screen state by itself. Every field is null in normal use and on Android; only `IosApp.kt` ever sets them, from
 * `SMUGVIEW_DEMO_*` environment variables.
 */
object DemoHooks {
    /** A navigation route to open a few seconds after start, e.g. `photo_grid/nMmnCR/Norway`. */
    var route: String? = null

    /** `info`, `share` or `size` (the "Share picture: which size?" prompt): the photo viewer shows its controls and opens that sheet/dialog once. */
    var sheet: String? = null
        private set

    private var sheetPending = false

    fun setSheet(value: String?) {
        sheet = value?.trim()?.lowercase()?.takeIf { it == "info" || it == "share" || it == "size" }
        sheetPending = sheet != null
    }

    /** True while [kind] is requested and not yet shown. Does not consume it, so an effect cancelled during its delay can start again. */
    fun wants(kind: String): Boolean = sheetPending && sheet == kind

    /** True once, for the first screen that asks for [kind]; false afterwards and whenever no hook is set. */
    fun takeSheet(kind: String): Boolean {
        if (!sheetPending || sheet != kind) return false
        sheetPending = false
        return true
    }

    /** True when a route may be asked for after start (`DEMO_TAGS`); the navigation then polls [takeLateRoute]. */
    var lateRouteEnabled = false

    private var lateRoute: String? = null

    fun setLateRoute(route: String?) { lateRoute = route }

    fun takeLateRoute(): String? = lateRoute.also { lateRoute = null }

    /** `DEMO_OFFLINE=<albumKey>|<title>`: the Collections tab makes a collection, saves that gallery in it, keeps it offline and opens it, once. */
    var offline: String? = null

    fun takeOffline(): String? = offline.also { offline = null }
}
