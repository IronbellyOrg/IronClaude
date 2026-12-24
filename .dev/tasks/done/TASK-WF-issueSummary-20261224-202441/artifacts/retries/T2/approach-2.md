Implementer claims, not verified.
Built the new name shapes inside the added check: a quote after the name or an underscore before it narrows the joiner to colon or equals on one line.
Made the open-quote walk read each stretch of a line once, because reading from the line start per name took 72 s on a long line.
Bounded how far an unquoted value is read for the same reason.
