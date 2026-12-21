//! Windows build: the window and the website tabs belong to the Electron shell, so the Linux "kiosk Chrome" driver
//! (chrome.rs + cdp.rs) is not compiled. These stand-ins keep the shared command code unchanged.
use crate::shim::AppHandle;

pub struct Chrome;

impl Chrome {
    pub fn open_any(&self, _url: &str) -> Result<(), String> {
        Err(na())
    }
    pub fn open(&self, _label: &str, _url: &str, _embed: bool) -> Result<serde_json::Value, String> {
        Err(na())
    }
    pub fn show(&self, _label: Option<&str>) -> Result<serde_json::Value, String> {
        Err(na())
    }
    pub fn close(&self, _label: &str) -> Result<serde_json::Value, String> {
        Err(na())
    }
    pub fn action(&self, _label: &str, _action: &str, _url: Option<String>) -> Result<serde_json::Value, String> {
        Err(na())
    }
    pub fn state(&self, _label: &str) -> Result<serde_json::Value, String> {
        Err(na())
    }
    pub fn probe(&self, _label: &str) -> Result<serde_json::Value, String> {
        Err(na())
    }
    pub fn window(&self, _action: &str) -> Result<serde_json::Value, String> {
        Err(na())
    }
}

fn na() -> String {
    "Website tabs are handled by the WorkDesk window on Windows".into()
}

pub fn get() -> Result<&'static Chrome, String> {
    Err(na())
}

pub fn check_chrome_url(url: &str) -> Result<String, String> {
    Ok(url.to_string())
}

pub fn log_path() -> String {
    String::new()
}

pub fn start(_app: &AppHandle, _url: &str, _kiosk: bool, _browser: Option<&str>, _ua: Option<String>) -> Result<(), String> {
    Err("WorkDesk on Windows runs inside its own window (start WorkDesk.exe).".into())
}

pub fn is_kiosk() -> bool {
    false
}

pub fn start_error() -> String {
    String::new()
}

pub fn raise_main() {}
