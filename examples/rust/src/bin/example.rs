use garde::Validate;
use reading::Reading;

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let good: Reading =
        serde_json::from_str(r#"{"station": "LHR", "temp_c": 12.5, "status": "ok"}"#)?;
    println!("{good:?}");

    // serde checks the shape...
    let wrong_type =
        serde_json::from_str::<Reading>(r#"{"station": "LHR", "temp_c": "12.5", "status": "ok"}"#);
    println!("{}", wrong_type.unwrap_err());

    // ...garde checks the values.
    let too_hot: Reading =
        serde_json::from_str(r#"{"station": "LHR", "temp_c": 999, "status": "ok"}"#)?;
    println!("{}", too_hot.validate().unwrap_err());

    println!("{}", schemars::schema_for!(Reading).as_value()["properties"]["temp_c"]);
    Ok(())
}
