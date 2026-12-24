use garde::Validate;
use reading::Reading;
use serde_json::{Map, Value, json};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let cases: Vec<Value> = serde_json::from_str(include_str!("../../../cases.json"))?;
    let (mut serde_only, mut with_garde) = (Map::new(), Map::new());
    for case in &cases {
        let name = case["name"].as_str().unwrap().to_string();
        let parsed = serde_json::from_str::<Reading>(case["json"].as_str().unwrap()).ok();
        let valid = parsed.as_ref().filter(|r| r.validate().is_ok());
        with_garde.insert(name.clone(), json!(valid));
        serde_only.insert(name, json!(parsed));
    }
    println!("{}", json!({"serde": serde_only, "serde + garde": with_garde}));
    Ok(())
}
