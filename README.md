# Fourbeat, the Claude version

A four-lane rhythm game you play in the browser, on a phone or a computer.

**Play the test site: https://philligoss0309-sudo.github.io/fourbeat-claude/**

This is a separate version for trying out new ideas. It is not the live game, which is at
https://philligoss0309-sudo.github.io/fourbeat/ with its own code and README in
[philligoss0309-sudo/fourbeat](https://github.com/philligoss0309-sudo/fourbeat).

## New in this version

- **Tour mode.** Seven stops with an upgrade to pick after each one. Static copies of the dancers claim lanes as mini bosses,
  and the headliner is a half-Static rival. Beat them with their signal restored to unlock their neon sign look.
- **Neon backup dancers.** Neon line dancers and phone charms join every normal song and light up as your streak grows, with new
  lights at 25, 50 and 100. You can turn them off in the options.
- **Tighter timing.** The notes in all 18 songs now land on the drums. They were about 35 ms early.
- **Tour story.** Six short chapters about Static and the neon signs, under Story on the Tour screen.
- **Chart editor.** Place your own notes on any of your songs, or make a new chart for a Fourbeat song. Tap notes in or play
  them in with the pads, test from any point, and share the chart as a link.
- **Your songs.** Add music files from your own device under Menu, Your songs. The game finds the beat and makes the notes.
  Files stay on your device and work offline.
- **Six looks.** Stage, Vector grid, Disc, PC player, Candy phone and Chrome video. The one you pick dresses every screen: menu,
  songs, Tour, Battle, versus and results. Choose one under Menu, Looks.
- **Battle.** Take turns with the computer on one song, throw effects at its board and swipe to block the ones it sends back.
- **Battle and Expert online.** Create a room, press Change and pick Battle to take on a friend, or set any song to Expert.
- **Emotes.** Four quick lines from your dancer in an online room, on keys 1 to 4 or the speech bubble.
- **Swipes, Slams and Glides everywhere.** Special moves now come up in Tour and versus too. Online, every player needs them on.
- **Picture-in-picture.** A small window with your dancer opens during songs, Tour and versus.
- **Versus and Tour effects.** Splash screens, cut-ins and callouts for lead changes, big streaks and Static's attacks.
- **How to Play.** A short interactive tutorial, started from the menu.
- **The menu is the stage.** The dancer, the grid and the equalizers move with the music, and Play drops the lanes in.
- **New menu frames.** Chrome borders with parts from each dancer, and lights that follow the song.
- **Music that carries on.** The countdown lands on the beat, a pause muffles the song and rewinds a little when you resume, and
  the results screen rolls into the next track.
- **Lighter and faster.** About 3.5 MB to download before the first tap, less work for each frame, and less memory used.

Everything in the live game when this version started is still here: the built-in songs, YouTube and SoundCloud, duos, story, unlocks and versus.

## Install it

- **iPhone or iPad:** open the test site in Safari, tap Share, then Add to Home Screen.
- **Android or computer:** open the test site in Chrome and use the Install button in the game's menu.

It installs as "Fourbeat Claude", next to the live game. After a first visit the default song plays offline, and other songs are
kept once you have played them. YouTube, SoundCloud and versus always need a connection.

## Your saves

The first visit starts from a copy of your live game's scores and unlocks, if you have any in that browser. After that the two
are separate, and nothing you do here changes the live game's saves.

## How it is published

This repository holds no game code. `GAME_COMMIT` names the exact commit of the
[game's repository](https://github.com/philligoss0309-sudo/fourbeat/tree/claude/optimize-2) to publish. Pushing to `main` here
tests that commit, builds it and updates the test site. To publish something newer, put its commit in `GAME_COMMIT` and push.
