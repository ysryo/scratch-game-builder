# Scratch 3 Blocks Reference

This file is a design aid, not a complete opcode catalogue. Confirm exact opcode names and input encodings against a known-good Scratch 3 project or the Scratch VM block definitions before emitting project JSON.

## Common event hats

- `event_whenflagclicked`
- `event_whenkeypressed`
- `event_whenthisspriteclicked`
- `event_whenbroadcastreceived`

## Common motion blocks

- `motion_movesteps`
- `motion_gotoxy`
- `motion_changexby`
- `motion_changeyby`
- `motion_setx`
- `motion_sety`
- `motion_ifonedgebounce`
- `motion_pointindirection`

## Common looks blocks

- `looks_say`
- `looks_sayforsecs`
- `looks_switchcostumeto`
- `looks_nextcostume`
- `looks_show`
- `looks_hide`
- `looks_gotofrontback`
- `looks_changesizeby`

## Common control blocks

- `control_wait`
- `control_repeat`
- `control_forever`
- `control_if`
- `control_if_else`
- `control_repeat_until`
- `control_stop`
- `control_create_clone_of`
- `control_start_as_clone`
- `control_delete_this_clone`

## Common sensing blocks

- `sensing_keypressed`
- `sensing_mousedown`
- `sensing_touchingobject`
- `sensing_touchingcolor`
- `sensing_timer`
- `sensing_resettimer`
- `sensing_mousex`
- `sensing_mousey`

## Common operators

- `operator_add`
- `operator_subtract`
- `operator_multiply`
- `operator_divide`
- `operator_random`
- `operator_gt`
- `operator_lt`
- `operator_equals`
- `operator_and`
- `operator_or`
- `operator_not`
- `operator_join`

## Common data blocks

- `data_setvariableto`
- `data_changevariableby`
- `data_showvariable`
- `data_hidevariable`
- `data_addtolist`
- `data_deleteoflist`
- `data_itemoflist`

## Block graph checklist

- Every block ID is unique within the project.
- Every referenced input block exists.
- `next` and `parent` relationships are coherent.
- Top-level hat blocks have `topLevel: true`, `parent: null`, and valid `x`/`y`.
- Non-top-level blocks have `topLevel: false`.
- Shadow blocks and real input blocks use correct Scratch input tuple forms.
- Variables referenced by blocks exist in the correct target/global scope.
- Broadcast IDs and names are consistent.

Do not guess unfamiliar opcode names. Inspect a known-good `.sb3` or official Scratch VM definitions when necessary.
