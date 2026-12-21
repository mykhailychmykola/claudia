# Lenna Remake

🍀 Claudia brings you good luck when sampling from an LLM. Same prompt, same temperature, luckier tokens.

🇺🇦 Українською її звати Клавдія, вона допомагає семплити найкращі токени. А коротко — Клава.

Computer vision community had Lenna. Vibe coding community has **Claudia**.

<p align="center">
  <a href="https://en.wikipedia.org/wiki/File:Lenna_(test_image).png">
    <img src="https://upload.wikimedia.org/wikipedia/en/7/7d/Lenna_%28test_image%29.png" width="220" alt="The classic Lenna test image, a woman looking over her shoulder in a feathered hat">
  </a>
  <br>
  <em>512 × 512. If you know, you know.</em>
  <br>
  <sub>Lenna · Photo by Dwight Hooker · <a href="https://en.wikipedia.org/wiki/File:Lenna_(test_image).png">Image source and credits</a></sub>
</p>

Don’t know who Lenna is? [Read about her on Wikipedia](https://en.wikipedia.org/wiki/Lenna).

And Claudia? [Claudia by anabology](https://claudia.gallery/claudia/) is the AI pop singer who made her debut in *Escape Velocity*.

In this fan remake, she trades the mic for a laptop. She types while you work in Codex and waves hello.

She also has a look for when you ask Codex to fix one typo and it changes 47 files.

<p align="center">
  <img src="./preview.gif" width="660" alt="Claudia showing all nine Codex reactions, including typing, waving, and frowning">
</p>

## Meet Claudia on your desktop

Claudia comes with all nine animations. On macOS or Linux, open the project folder in a terminal and run

```sh
sh install.sh
```

Select Claudia in Codex. That’s it.

<details>
<summary>Want to make your own version?</summary>

Start with a transparent 1293 × 1216 PNG. Save it as `artwork/poses.png`.
Use three columns, each 431 pixels wide. Leave the gaps between rows transparent.

| Vertical pixels (inclusive) | Left | Center | Right |
| --- | --- | --- | --- |
| 0–396 | Surprised | Smiling | Eyes closed |
| 409–799 | Typing | Looking up | Waving |
| 810–1204 | Facing right | Frowning | Laughing |

With Python 3.9+ and ImageMagick 7 installed, run these commands from the project folder.

```sh
python3 -m scripts.build
./install.sh
```

The [build script](scripts/build.py) replaces `Claudia/spritesheet.webp`.
The installer updates Claudia in `~/.codex/pets/Claudia/` or under `CODEX_HOME` if you set it.

</details>
