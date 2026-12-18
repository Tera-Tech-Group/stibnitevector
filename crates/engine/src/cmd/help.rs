//! Help → Norite links (the suite, this app, and its documentation). The commands return the URL;
//! the frontend opens it.

use serde_json::{Value, json};

use super::{CommandSpec, Result, always, cmd};

/// The app's slug on norite.studio.
pub const APP_ID: &str = "stibnitevector";
pub const WEBSITE_URL: &str = "https://norite.studio";
pub const APP_PAGE_URL: &str = "https://norite.studio/stibnitevector";
pub const DOCS_URL: &str = "https://norite.studio/docs/stibnitevector";

/// This app's page on the Norite site.
pub fn app_page_url() -> String {
    APP_PAGE_URL.to_string()
}

/// This app's documentation.
pub fn docs_url() -> String {
    DOCS_URL.to_string()
}

/// This product's source repository.
pub fn github_url() -> String {
    "https://github.com/Tera-Tech-Group/stibnitevector".to_string()
}

pub fn specs() -> Vec<CommandSpec> {
    vec![
        cmd!(query "help.website", "Norite Suite website", ["Help"], None, "{} → {url}", always, |_, _| url(WEBSITE_URL.into())),
        cmd!(query "help.appPage", "StibniteVector web page", ["Help"], None, "{} → {url} this app's page", always, |_, _| url(app_page_url())),
        cmd!(query "help.docs", "StibniteVector documentation", ["Help"], None, "{} → {url}", always, |_, _| url(docs_url())),
        cmd!(query "help.github", "StibniteVector on GitHub", ["Help"], None, "{} → {url} source code", always, |_, _| url(github_url())),
        cmd!(query "help.links", "Links", [], None, "{} → {website, appPage, docs, github}", always, |_, _| {
            Ok(json!({ "website": WEBSITE_URL, "appPage": app_page_url(), "docs": docs_url(), "github": github_url() }))
        }),
    ]
}

fn url(u: String) -> Result<Value> {
    Ok(json!({ "url": u }))
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::Session;

    #[test]
    fn links() {
        let mut s = Session::new();
        assert_eq!(s.execute("help.appPage", &json!({})).unwrap()["url"], "https://norite.studio/stibnitevector");
        assert_eq!(s.execute("help.docs", &json!({})).unwrap()["url"], "https://norite.studio/docs/stibnitevector");
        assert_eq!(s.execute("help.github", &json!({})).unwrap()["url"], "https://github.com/Tera-Tech-Group/stibnitevector");
        assert_eq!(s.execute("help.links", &json!({})).unwrap()["website"], "https://norite.studio");
        assert!(s.execute("help.discord", &json!({})).is_err());
    }
}
