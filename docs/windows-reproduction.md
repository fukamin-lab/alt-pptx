# Windows 再現手順

Alt-Pptx の基点は 758db2e、比較対象の Alt-Xlsx は 89e4ebb。Windows MSVC x64、Rust 1.98.1 で、共有ターゲットを使用せず src-tree から実行する。

```powershell
$env:CARGO_TARGET_DIR = "$PWD/../target"
cargo fetch --locked --target x86_64-pc-windows-msvc
cargo fmt --all -- --check
cargo test --workspace --locked --offline -j 4 --no-fail-fast
cargo clippy --workspace --all-targets --locked --offline -j 4 -- -D warnings
```

実行時の依存取得エラーやリンク失敗はテスト未実行として扱う。既存の dist は検証済みの置換候補ができるまで保全する。
