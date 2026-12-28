# Alt-Pptx

<img src="assets/app-icon/hicolor/128x128/apps/io.github.fukaminlab.altpptx.png" width="80" height="80" alt="Alt-Pptx">

Alt-Pptx は、スライドの作成、編集、発表、書き出しができる Rust 製のプレゼンテーションアプリです。デスクトップで PPTX を編集でき、CLI で複数のスライドをまとめて画像にできます。

現在は開発版で、Windows 用の配布は保留中です。既存の資料を試すときはコピーを使い、保存後にレイアウトやフォントを確認してください。

## スライドを作って発表する

1. アプリを起動し、ホームで「空白のプレゼンテーション」かテンプレートを選びます。手元の資料は「ファイル」→「開く」で読み込みます。
2. 「ホーム」→「新しいスライド」でページを追加します。「レイアウト」で見出しや本文の配置を選び、枠内に文字を入力します。
3. 「挿入」で画像、図形、表、グラフを追加します。話す内容は画面下部の「ノート」に書き込めます。
4. 「画面切り替え」でページ間の効果を選び、右上の「発表」で現在のスライドから再生します。
5. 「ファイル」→「名前を付けて保存」で編集用の資料を残します。配布用の PDF や画像は「エクスポート」で作成します。

日本語表示に切り替えるには「ファイル」→「オプション」から表示言語に「日本語」を選びます。設定は次回の起動時にも使われます。一部の項目は英語で表示されます。

| 用途 | 形式 |
|---|---|
| 開いて編集・保存 | PowerPoint（`.pptx`）、専用形式（`.deckcraft`） |
| 旧形式の読み込み | `.ppt`、`.pot`、`.pps`。保存には別の名前と形式を選びます |
| 書き出し | PDF、PNG、JPEG、アニメーション GIF、テキスト、Markdown |

## Windows でビルドする

Git、Rust 1.95 以上の MSVC 版、Visual Studio Build Tools の C++ ビルドツールと Windows SDK を用意します。以下は PowerShell 用です。初回は依存パッケージとフォントを取得します。

```powershell
git clone https://github.com/fukamin-lab/alt-pptx.git
cd alt-pptx
git clone https://github.com/storytold/craft-fonts.git ../craft-fonts
git -C ../craft-fonts checkout --detach 37827adc41fd165f9a9234ac40f94dbad353aa69
$env:CRAFT_FONTS_DIR = (Resolve-Path ../craft-fonts).Path
$env:CRAFT_FONTS_REQUIRED = "1"
$env:ALT_PPTX_REQUIRE_WINRES = "1"
$env:CARGO_TARGET_DIR = Join-Path $PWD "target"
cargo build --release --locked -j 4 -p alt-pptx -p alt-pptx-cli
.\target\release\alt-pptx.exe --sample
```

`--sample` を外すと通常起動します。日本語の辞書は本体に含まれます。上のビルドでは BIZ UDPGothic と Inter などのフォントも同梱します。すでに `../craft-fonts` がある場合は、新たにクローンせず、指定の版を別の作業用フォルダーに用意して `CRAFT_FONTS_DIR` にそのパスを設定してください。

Linux でのビルドには音声用の ALSA 開発ヘッダーも必要です。Debian・Ubuntu では `libasound2-dev`、Fedora では `alsa-lib-devel` が該当します。

## CLI で資料を変換する

リポジトリのルートで次の例を実行すると、サンプルの全ページが `out` に連番の PNG として保存されます。続いて同じ資料を PPTX に書き出し、ページ情報を確認して PDF に変換します。

```powershell
$cli = ".\target\release\alt-pptx-cli.exe"
& $cli render --sample --all --scale 1 out
& $cli run --sample --export sample.pptx
& $cli info sample.pptx
& $cli convert sample.pptx sample.pdf
```

特定のページだけを画像にするには `& $cli render sample.pptx --slide 0 first.png` を使います。先頭ページの番号は 0 です。編集コマンドは `& $cli commands` で一覧表示し、`& $cli describe shape.insert` で引数を確認できます。

## MCP で操作する

MCP クライアントに CLI の実行ファイルを登録し、読み込み用と書き込み用に既存のフォルダーをそれぞれ指定します。次の例はアプリのウィンドウを開かず、標準入出力で要求を待ちます。

```powershell
New-Item -ItemType Directory -Force ./input, ./output | Out-Null
& $cli mcp --automation-read-root (Resolve-Path ./input).Path --automation-write-root (Resolve-Path ./output).Path
```

両方の指定が必要です。Windows で大文字・小文字を区別するフォルダーのアクセス制限にテスト失敗があるため、機密資料を含まない専用の作業場所で試してください。

## 開発と検証

- [Windows のテスト手順](docs/windows-reproduction.md)
- [MCP のクライアント設定とツール一覧](docs/mcp.md)
- [デスクトップの制御プロトコル](docs/control-protocol.md)
- [PDF の出力と検査](crates/pdf/README.md)
- [構成と処理の流れ](docs/architecture.md)

### ログの確認

Windows では %APPDATA%\Alt-Pptx\logs\alt-pptx.log に起動や読み込みの記録が残ります。直前の起動のログは同じ場所の alt-pptx.1.log です。不具合を報告するときは、ファイル名や個人情報を取り除き、再現手順と該当部分だけを共有してください。

## License and credits

Alt-Pptx is dual-licensed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option.
Copyright (c) 2026 ArtCraft Team and the Alt-Pptx contributors. Required notices are in [NOTICE](NOTICE).

Bundled fonts, icons, images and other assets keep their own open licenses; each one is listed
with its author, source and license in [ATTRIBUTION.md](ATTRIBUTION.md).

Alt-Pptx's themes, layouts, shape geometry, icons and sample decks are original work, drawn or
generated in code; no proprietary artwork, fonts, themes or templates are used.

The ArtCraft name, wordmark and logos in [`docs/brand/`](docs/brand/) are trademarks of the
ArtCraft Team and are not covered by this license. They may be used only unmodified, and only as
part of this repository and Alt-Pptx, under [`docs/brand/LICENSE-brand.txt`](docs/brand/LICENSE-brand.txt).
Forks and modified versions must remove them.

Alt-Pptx is based on [DeckCraft](https://github.com/storytold/deckcraft) by the DeckCraft contributors and the ArtCraft team.
