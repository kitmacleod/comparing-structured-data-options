use garde::Validate;
use schemars::JsonSchema;
use serde::{Deserialize, Serialize};

#[derive(Debug, Serialize, Deserialize, JsonSchema)]
#[serde(rename_all = "lowercase")]
pub enum Status {
    Ok,
    Suspect,
}

#[derive(Debug, Serialize, Deserialize, JsonSchema, Validate)]
pub struct Reading {
    #[garde(length(min = 1))]
    pub station: String,
    #[garde(range(min = -90.0, max = 60.0))]
    pub temp_c: f64,
    #[garde(skip)]
    pub status: Status,
    #[garde(skip)]
    pub note: Option<String>,
}
