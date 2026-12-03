package com.smugview.app.ui.text

import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertNull

/** Finding #32: SmugMug sends `Title: ""` with the text in `Caption`; an empty title must not hide the caption (the demo gallery, 2026-12-03). */
class PhotoTitleTest {
    @Test fun `an empty title falls back to the caption`() = assertEquals("Baby Alpaca", photoTitle("", "Baby Alpaca"))
    @Test fun `a blank title falls back to the caption`() = assertEquals("Baby Alpaca", photoTitle("  ", "Baby Alpaca"))
    @Test fun `a real title wins over the caption`() = assertEquals("Sunrise", photoTitle("Sunrise", "Shot at 6am"))
    @Test fun `a missing title uses the caption`() = assertEquals("Baby Alpaca", photoTitle(null, "Baby Alpaca"))
    @Test fun `nothing to show is null`() { assertNull(photoTitle("", "")); assertNull(photoTitle(null, null)) }
}
