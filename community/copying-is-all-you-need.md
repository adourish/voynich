# Copying is all you need (a scribe-imitation procedure)

**Credit:** Reddit user andrewmarcus on r/voynich, sharing a paper and Python code on Zenodo:
https://zenodo.org/records/25258711 . It builds on Timm and Schinner's self-citation work.

**What they report** (their summary, shortened): a procedure imitates a scribe copying words from an earlier page with
small edits — swap or replace signs, add flourishes. It has 17 settings. An evolutionary search fits the settings so the
made-up text matches the real book on 19 measures. For the Voynich, the self-copying idea was *not* rejected (p = 0.25).
For ten control texts (six languages, four ciphers) it *was* rejected (p = 0.001). Their conclusion: the text is most
likely meaningless, made by copying and changing.

**Our note.** This is the one idea still open on our side — "a text that copies itself" — done carefully and with
controls. It is the same family as the Timm-Schinner copy-and-change text we already use as a control (see
[../KNOWN.md](../KNOWN.md)). Our own top test just gave self-copying a *modest* yes: repeated runs sit stacked a little
more than chance, most of all in Currier A (see [../STACK.md](../STACK.md)). And our next planned test — how word
look-alikes fade with distance up the page — is close to what this procedure models. Worth reading closely and, if we can,
running their code against our frozen measures. We have not checked the paper or reproduced it.
