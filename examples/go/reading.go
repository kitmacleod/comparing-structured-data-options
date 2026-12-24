package main

// Reading uses a pointer for TempC so that "missing" and "zero" stay different.
type Reading struct {
	Station string   `json:"station" validate:"required" jsonschema:"Station code"`
	TempC   *float64 `json:"temp_c" validate:"required,gte=-90,lte=60" jsonschema:"Air temperature in Celsius"`
	Status  string   `json:"status" validate:"oneof=ok suspect"`
	Note    string   `json:"note,omitempty"`
}
