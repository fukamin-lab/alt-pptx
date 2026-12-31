//! The window title, Quick Access Toolbar and presentation actions.

use craft::keymap::CommandRef;
use craft::theme::Variant;
use craft::ui::buttons::Button;
use craft::ui::contract::{BodyCx, Props as _, Show as _};
use craft::ui::shell::TitleBar;
use serde_json::json;

use crate::SlideApp;

/// Shows the document title and command bars using the host's window frame.
pub fn title_bar(app: &mut SlideApp, ui: &mut egui::Ui, _cx: &mut BodyCx<'_>) {
    let document = app.session.active().map(|doc| format!("{}{}", doc.title(), if doc.is_dirty() { " •" } else { "" }));
    let mut open_search = false;
    let bar = ui.max_rect();
    let centre = bar.center().x;
    let clip = ui.clip_rect();
    TitleBar::new().show_fitted(
        ui,
        |ui, cx| {
            let t = crate::theme::Tokens::get(ui.ctx());
            let mut full = cx.rect;
            full.min.x = bar.left();
            full.max.x = bar.right();
            let leading_clip = ui.clip_rect();
            ui.set_clip_rect(clip);
            super::metal::liquid_metal(ui, full, false);
            ui.set_clip_rect(leading_clip);
            let width = (ui.ctx().content_rect().width() * 0.28).clamp(160.0, 320.0);
            let rect = egui::Rect::from_center_size(egui::pos2(centre, cx.rect.center().y), egui::vec2(width, 26.0));
            let mut left = cx.rect;
            left.max.x = (rect.left() - 12.0).max(left.left());
            ui.scope_builder(egui::UiBuilder::new().max_rect(left), |ui| {
                ui.shrink_clip_rect(left);
                let (icon, _) = ui.allocate_exact_size(egui::vec2(20.0, 20.0), egui::Sense::hover());
                ui.painter().rect_filled(icon, 4.0, t.accent);
                let pen = egui::Stroke::new(2.0, t.accent_text);
                let stem = icon.center() - egui::vec2(3.0, 5.0);
                ui.painter().line_segment([stem, stem + egui::vec2(0.0, 11.0)], pen);
                let bowl = egui::Rect::from_min_size(stem, egui::vec2(7.0, 6.0));
                ui.painter().rect_stroke(bowl, 2.0, pen, egui::StrokeKind::Middle);
                super::qat::bar(app, ui);
                if let Some(name) = &document {
                    let room = ui.available_width();
                    if room >= 40.0 {
                        ui.add_sized([room, 26.0], egui::Label::new(egui::RichText::new(name).strong()).truncate()).on_hover_text(name);
                    }
                }
            });
            let search = tl!("Search commands");
            let response =
                ui.put(rect, egui::Button::new(egui::RichText::new(search).size(12.5)).fill(t.field_bg).stroke(egui::Stroke::new(1.0, t.border)));
            let lens = rect.left_center() + egui::vec2(13.0, -1.0);
            let stroke = egui::Stroke::new(1.4, t.text_dim);
            ui.painter().circle_stroke(lens, 4.5, stroke);
            ui.painter().line_segment([lens + egui::vec2(3.2, 3.2), lens + egui::vec2(7.0, 7.0)], stroke);
            open_search = response.clicked();
        },
        |ui, _| {
            Button::command(CommandRef::new("show.fromCurrent")).label(tl!("  Present  ").trim()).variant(Variant::PRIMARY).show(ui);
        },
    );
    if open_search {
        let _ = app.run("app.palette", json!({}));
    }
}
