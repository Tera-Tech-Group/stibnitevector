//! Norite suite and StibniteVector brand assets and theme (Norite brand guide v3).
//!
//! The SVGs in `docs/brand/` and `assets/app-icon/` are the approved Norite kit, used unchanged.

use std::collections::BTreeMap;
use std::sync::{Arc, OnceLock};

use craft::theme::{ColorToken, ContrastIntent, ModePins, ModeSeeds, Pins, Rgba, Seeds, Status, ThemeDef, ThemeId, Variants};
use egui::ColorImage;

/// StibniteVector app icon (flat lead gray `#4B4F58`, Bone `#F2EEE6` glyph).
pub(crate) const ICON_SVG: &[u8] = include_bytes!("../../../assets/app-icon/stibnitevector.svg");
/// 128 px PNG for the app bar and About box.
const ICON_PNG: &[u8] = include_bytes!("../../../assets/app-icon/hicolor/128x128/apps/studio.norite.stibnitevector.png");
/// Norite horizontal lockup for light grounds (Ink on Bone).
pub(crate) const NORITE_LOCKUP_LIGHT: &[u8] = include_bytes!("../../../docs/brand/norite-lockup-light.svg");
/// Norite horizontal lockup for dark grounds (Bone on Ink).
pub(crate) const NORITE_LOCKUP_DARK: &[u8] = include_bytes!("../../../docs/brand/norite-lockup-dark.svg");

/// StibniteVector flat badge colour (`#4B4F58`).
pub const ACCENT_RGB: [u8; 3] = [0x4B, 0x4F, 0x58];

/// Norite palette (brand guide v3).
pub mod palette {
    use craft::theme::Rgba;

    /// Primary light ground (`#F2EEE6`).
    pub const BONE: Rgba = Rgba::rgb(0xF2, 0xEE, 0xE6);
    /// Raised light surfaces (`#FAF8F4`).
    pub const PAPER: Rgba = Rgba::rgb(0xFA, 0xF8, 0xF4);
    /// Dark ground and light-mode ink (`#141414`).
    pub const INK: Rgba = Rgba::rgb(0x14, 0x14, 0x14);
    /// Raised dark surfaces (`#2A2A2D`).
    pub const SLATE: Rgba = Rgba::rgb(0x2A, 0x2A, 0x2D);
    /// Secondary text on light grounds (`#6F6A62`).
    pub const STONE: Rgba = Rgba::rgb(0x6F, 0x6A, 0x62);
    /// Hairlines and borders on light grounds (`#D9D3C7`).
    pub const RULE: Rgba = Rgba::rgb(0xD9, 0xD3, 0xC7);
    /// StibniteVector badge (`#4B4F58`).
    pub const STIBNITE_BADGE: Rgba = Rgba::rgb(super::ACCENT_RGB[0], super::ACCENT_RGB[1], super::ACCENT_RGB[2]);
    /// StibniteVector tint for type on dark grounds (`#A9B4C4`).
    pub const STIBNITE_TINT: Rgba = Rgba::rgb(0xA9, 0xB4, 0xC4);
}

/// The Norite StibniteVector theme: Bone/Paper light grounds, Ink/Slate dark grounds, and the
/// lead-gray badge (`#4B4F58` light / `#A9B4C4` dark) as the single product accent.
pub(crate) fn theme() -> Arc<ThemeDef> {
    static THEME: OnceLock<Arc<ThemeDef>> = OnceLock::new();
    Arc::clone(THEME.get_or_init(build_theme))
}

fn build_theme() -> Arc<ThemeDef> {
    use ColorToken as T;
    use palette::{BONE, INK, PAPER, RULE, SLATE, STIBNITE_BADGE, STIBNITE_TINT, STONE};

    let light: Pins = [
        (T::AccentIndicator, STIBNITE_BADGE),
        (T::AccentFill, STIBNITE_BADGE),
        (T::AccentFillPressed, STIBNITE_BADGE),
        (T::AccentSoft, Rgba::rgb(0xE4, 0xE6, 0xEA)),
        (T::AccentText, Rgba::rgb(0x2E, 0x32, 0x38)),
        (T::LineBorder, RULE),
        (T::LineDivider, Rgba::rgb(0xE4, 0xDF, 0xD5)),
        (T::LineFocus, STIBNITE_BADGE),
        (T::StateHover, Rgba::rgb(0xEA, 0xE5, 0xDB)),
        (T::StatePressed, Rgba::rgb(0xE0, 0xD9, 0xCD)),
        (T::StateSelected, Rgba::rgb(0xE2, 0xE5, 0xEA)),
        (T::SurfaceBackground, BONE),
        (T::SurfaceCanvas, BONE),
        (T::SurfaceChrome, PAPER),
        (T::SurfacePanel, PAPER),
        (T::SurfaceRaised, PAPER),
        (T::SurfaceSunken, Rgba::rgb(0xFD, 0xFC, 0xF9)),
        (T::TextNormal, INK),
        (T::TextMuted, STONE),
        (T::TextFaint, Rgba::rgb(0x5E, 0x59, 0x52)),
        (T::TextOnAccentFill, BONE),
        (T::TextOnPrimary, BONE),
    ]
    .into_iter()
    .collect();

    let dark: Pins = [
        (T::AccentIndicator, STIBNITE_TINT),
        (T::AccentFill, STIBNITE_TINT),
        (T::AccentFillPressed, STIBNITE_BADGE),
        (T::AccentSoft, Rgba::rgb(0x2A, 0x2E, 0x34)),
        (T::AccentText, STIBNITE_TINT),
        (T::LineBorder, Rgba::rgb(0x3C, 0x3C, 0x40)),
        (T::LineDivider, Rgba::rgb(0x32, 0x32, 0x36)),
        (T::LineFocus, STIBNITE_TINT),
        (T::StateHover, Rgba::rgb(0x34, 0x34, 0x38)),
        (T::StatePressed, Rgba::rgb(0x3F, 0x3F, 0x44)),
        (T::StateSelected, Rgba::rgb(0x2A, 0x2E, 0x34)),
        (T::SurfaceBackground, INK),
        (T::SurfaceCanvas, INK),
        (T::SurfaceChrome, SLATE),
        (T::SurfacePanel, SLATE),
        (T::SurfaceRaised, SLATE),
        (T::SurfaceSunken, Rgba::rgb(0x1B, 0x1B, 0x1D)),
        (T::TextNormal, BONE),
        (T::TextMuted, Rgba::rgb(0xB9, 0xB4, 0xAA)),
        (T::TextFaint, Rgba::rgb(0x9E, 0x99, 0x90)),
        (T::TextOnAccentFill, INK),
        (T::TextOnPrimary, BONE),
    ]
    .into_iter()
    .collect();

    let high_contrast_dark: Pins = [(T::SurfaceRaised, SLATE)].into_iter().collect();
    let id = ThemeId::parse("norite.stibnite").unwrap_or_else(|_| ThemeId::suite_default());
    Arc::new(ThemeDef {
        id,
        name: "Norite StibniteVector".to_owned(),
        version: 1,
        based_on: None,
        author: None,
        description: None,
        seeds: Seeds {
            neutral: SLATE,
            accent: STIBNITE_BADGE,
            status: Status {
                good: Rgba::rgb(0x3F, 0x75, 0x50),
                warn: Rgba::rgb(0xD3, 0xA0, 0x43),
                bad: Rgba::rgb(0xC9, 0x4A, 0x38),
                info: Rgba::rgb(0x28, 0x7A, 0xA9),
            },
        },
        mode_seeds: ModeSeeds::default(),
        shape: None,
        variants: Variants::Both,
        pins: ModePins { light, dark },
        high_contrast: ModePins { light: Pins::default(), dark: high_contrast_dark },
        contrast_intent: ContrastIntent::Standard,
        icon_pack: None,
        app_icons: None,
        apps: BTreeMap::new(),
    })
}

/// The key a `Picture` stores the brand mark's texture under.
pub(crate) const BRAND_KEY: u64 = 0x5354_4942_4E49_5445;

/// The icon's pixels (one transparent pixel if it couldn't be decoded, which a test rules out).
fn decode() -> ColorImage {
    match craft_image_codecs::decode_as(craft_image_codecs::Format::Png, ICON_PNG) {
        Ok(img) => ColorImage::from_rgba_unmultiplied([img.width() as usize, img.height() as usize], &img.to_rgba8()),
        Err(_) => ColorImage::filled([1, 1], egui::Color32::TRANSPARENT),
    }
}

/// The brand mark's image, decoded on first use.
/// Bytes of the embedded SVG mark and Norite lockups.
pub(crate) const EMBEDDED_MARK_BYTES: usize = ICON_SVG.len() + NORITE_LOCKUP_LIGHT.len() + NORITE_LOCKUP_DARK.len();

pub(crate) fn image() -> Arc<ColorImage> {
    const { assert!(EMBEDDED_MARK_BYTES > 0) };
    static IMAGE: OnceLock<Arc<ColorImage>> = OnceLock::new();
    IMAGE.get_or_init(|| Arc::new(decode())).clone()
}

#[cfg(test)]
mod tests {
    use craft::theme::{Appearance, Contrast, Mode, Size, TextSize, resolve};

    use super::{image, palette, theme};

    #[test]
    fn the_icon_is_not_the_transparent_fallback() {
        let img = image();
        let [w, h] = img.size;
        assert!(w > 1 && h > 1, "{:?}", img.size);
        let centre = img.pixels[(h / 2) * w + w / 2].a();
        assert_eq!(centre, 255, "the centre is opaque");
        assert!(img.pixels[0].a() < centre, "the rounded corner is more transparent than the centre");
    }

    #[test]
    fn norite_theme_resolves_brand_palette_in_light_and_dark() {
        let def = theme();
        assert_eq!(def.name, "Norite StibniteVector");
        let appearance =
            |mode| Appearance { mode, contrast: Contrast::Standard, size: Size::Comfortable, text_size: TextSize::default(), reduced_motion: false };
        let light = resolve(&def, appearance(Mode::Light), None);
        assert_eq!(light.tokens.color.surface.background, palette::BONE);
        assert_eq!(light.tokens.color.surface.panel, palette::PAPER);
        assert_eq!(light.tokens.color.text.normal, palette::INK);
        assert_eq!(light.tokens.color.accent.fill, palette::STIBNITE_BADGE);

        let dark = resolve(&def, appearance(Mode::Dark), None);
        assert_eq!(dark.tokens.color.surface.background, palette::INK);
        assert_eq!(dark.tokens.color.surface.panel, palette::SLATE);
        assert_eq!(dark.tokens.color.text.normal, palette::BONE);
        assert_eq!(dark.tokens.color.accent.fill, palette::STIBNITE_TINT);
    }
}
