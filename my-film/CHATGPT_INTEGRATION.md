# ChatGPT and StudioCraft

Written 2026-12-23. Tested parts say "tested"; anything not tried says so.

## What works now

| Where ChatGPT runs | State |
|---|---|
| ChatGPT / Codex app **on this computer** | Connected. The website must be running. |
| ChatGPT **in a browser or on the phone** | Built and tested on this computer only. **Not reachable from the internet**, because there is no public address yet. |

There is no public MCP address to give you yet. Making one opens a door from the internet to this computer, so it waits for your yes.

- Website on this computer: `http://localhost:4860`
- Website on your phone, same Wi-Fi: the address in Settings, Phone and devices
- MCP address, this computer only, off until you switch it on: `http://localhost:4861/mcp`
- OpenAPI file: `studio/web/openapi.json` (live copy at `/openapi.json` on port 4861)

## What ChatGPT can do

| Tool | What it does | Permission |
|---|---|---|
| `list_projects`, `get_project` | Films, their state, scenes and faults | look |
| `list_videos`, `list_youtube_videos`, `see_video` | Finished videos, the public ones, real pictures from a finished one | look |
| `get_video_preview` | Real pictures from a film at the times you name | look |
| `get_render_status`, `get_production_queue`, `get_studio_status` | What is being made now | look |
| `get_final_video` | Which finished file there is | look |
| `get_channel_analytics`, `get_subscriber_count`, `get_video_analytics`, `get_video_retention`, `get_swipe_away_rate`, `get_monetization_progress` | Real numbers from the last YouTube update | look |
| `refresh_analytics` | Reads YouTube again now | look |
| `get_vidiq_insights`, `get_tubebuddy_insights` | Saved results, no credits are spent | look |
| `get_available_skills`, `get_studio_notes`, `get_claude_response` | Skills, what the studio learned, and what Claude answered | look |
| `see_website` | Pictures of the website's own pages (Home, Create, Live Studio, My Videos, Analytics, Help) for a review of the design. Never the settings or the chat | look |
| `request_edit` | Asks for a change to a scene; the website makes it like the Edit tab does | make |
| `update_script` | Asks for a change of the words | make |
| `create_video` | Starts a new video, in the animation style you name (see below) | make |
| `submit_idea` | Adds an idea, also with a style; near copies are refused, and it has no score until Claude judges it | make |
| `send_claude_message` | Writes in the Claude chat of the website | make |
| `save_upload_text`, `add_task`, `finish_task` | Saves a title, description or tags for a finished video; the to do list | make |

### The animation style

`create_video` and `submit_idea` have the field `animation`:

| Value | Style |
|---|---|
| `normal` | Normal: drawn people in detailed 3D places. Used when the field is left out |
| `stick` | Stickman: cinematic 3D stick figures |
| `blocky` | Roblox Style: block people in block worlds |

- ChatGPT should send what you said and never choose another style by itself.
- A style can be closed because its engine is not finished. Then `create_video` is refused, the answer says why, and **nothing is started**. The video is never made in another style instead. `submit_idea` still works: the idea waits.
- Any other word is refused too.
- A Stickman film without a voice can only be chosen on the website, not here.

**No tool** can upload, publish, delete, spend money, change settings, open files or run commands. Uploading stays a button that only you can press on the website.

## How it is protected

- The door is off by default and only this computer can switch it on.
- You approve every connection with a code from this computer. It works once, for 10 minutes. After five wrong tries the code is thrown away, and guessing is slowed down.
- You choose "only look" or "look and ask for changes" for each connection.
- Access lasts one hour and renews itself for up to 60 days. A stolen old key closes the whole connection.
- Keys are stored only as fingerprints. Folder names of this computer are removed from answers.
- With a public address set, only ChatGPT's own return addresses can register.
- Close a connection any time: Settings, ChatGPT, Close.

## Use it on this computer

1. Open the ChatGPT app, start a Codex chat in the `my-film` folder.
2. Write, for example: *Use StudioCraft: show me scene 3 of strength and ask for a warmer light there.*

## Connect ChatGPT on the web or phone (after there is a public address)

1. On this computer: Settings, ChatGPT, **Switch on**, put in the public address, Save.
2. In ChatGPT: Plugins, plus, **Add custom MCP server**. Name: StudioCraft. Address: your public address followed by `/mcp`. Sign-in: OAuth.
3. A StudioCraft page opens. Press **Make a sign-in code** on this computer and type the code there, never in a chat.
4. Check the list of tools and finish.

OpenAI's pages did not say which ChatGPT plans have this button, so look there first.

## Tests

| Test | Result |
|---|---|
| Sign-in, permissions, wrong codes, stolen keys, pictures, all 16 asked tools (`node --no-warnings studio/web/test/remote.mjs`) | 43 of 43 passed, 2026-12-23 |
| Settings buttons: on, code, wrong address refused, off, door really closed | passed, 2026-12-23 |
| Looking, pictures, queue, writing to Claude, near copy refused, through this computer's connection | passed, 2026-12-23 |
| Connecting from ChatGPT on the web | **not tested**, needs the public address |

## Good to know

- It works only while this computer and the website are on. There is no cloud server.
- Sentences ChatGPT sends are treated as wishes for a video. They cannot unlock anything.
