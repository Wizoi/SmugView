package com.smugview.app.ui.text

/** The text a photo is shown under: its title, else its caption. SmugMug sends `Title: ""` when only a caption is set, so blank counts as missing. */
fun photoTitle(title: String?, caption: String?): String? =
    title?.takeIf { it.isNotBlank() } ?: caption?.takeIf { it.isNotBlank() }
