# Failure Analysis — ts_06_pagination_cursor_codec

`flawed_subtle.ts` treats Base64URL encoding as security with no cryptographic MAC, letting any client forge arbitrary cursors, bypass wrong-secret checks, and replay cursors across mismatched sort columns.
