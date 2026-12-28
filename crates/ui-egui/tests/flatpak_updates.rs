//! Release and source Flatpaks must block the upstream update helper permissions.
fn finish_args(manifest: &str) -> Vec<&str> {
    manifest
        .split("finish-args:")
        .nth(1)
        .unwrap_or_default()
        .lines()
        .take_while(|line| line.is_empty() || line.starts_with(' ') || line.starts_with('#'))
        .filter_map(|line| line.trim().strip_prefix("- "))
        .map(|arg| arg.trim_matches(['\'', '"']))
        .collect()
}

#[test]
fn flatpaks_restrict_update_permissions() {
    let manifests = [
        include_str!("../../../packaging/linux/flatpak/io.github.fukaminlab.altpptx.bundle.yml"),
        include_str!("../../../packaging/linux/flatpak/io.github.fukaminlab.altpptx.yml"),
    ];
    let args = manifests.map(finish_args);
    assert_eq!(args[0], args[1], "source and release permissions must agree");
    for permissions in args {
        assert!(permissions.contains(&"--share=network"), "loopback control needs networking");
        for forbidden in ["--talk-name=org.freedesktop.Flatpak", "--filesystem=xdg-data/ArtCraft/versions:ro"] {
            assert!(!permissions.contains(&forbidden), "updater permission present: {forbidden}");
        }
    }
}
