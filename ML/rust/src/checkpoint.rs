//! Resumable chunk checkpointing for large dataset generation.
use std::fs;
use std::path::Path;

use serde::{Deserialize, Serialize};

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct DatasetCheckpoint {
    pub dataset: String,
    pub last_completed_end: u64,
    pub total_rows: u64,
    pub incomplete_rows: u64,
    pub elapsed_seconds: f64,
}

pub fn load_checkpoint(path: &Path) -> Option<DatasetCheckpoint> {
    if !path.exists() {
        return None;
    }
    let txt = fs::read_to_string(path).ok()?;
    serde_json::from_str(&txt).ok()
}

pub fn save_checkpoint(path: &Path, ckpt: &DatasetCheckpoint) -> std::io::Result<()> {
    if let Some(parent) = path.parent() {
        fs::create_dir_all(parent)?;
    }
    let tmp = path.with_extension("json.tmp");
    fs::write(&tmp, serde_json::to_string_pretty(ckpt).unwrap())?;
    fs::rename(&tmp, path)
}
