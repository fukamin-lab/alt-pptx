# Windows font build

From src-tree, use a clean craft-fonts checkout at 37827adc41fd165f9a9234ac40f94dbad353aa69.
Set CRAFT_FONTS_DIR to the absolute checkout directory and CRAFT_FONTS_REQUIRED=1.
Run `python tools/windows/font_notices.py "$env:CRAFT_FONTS_DIR" ../dist/font-notices` before packaging.
Ship that entire folder alongside NOTICE, LICENSE-MIT and LICENSE-APACHE. The manifests
describe the inputs. Inspect the generated craft_fonts.rs separately for excluded families.
