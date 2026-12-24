// Package reading decodes and checks weather readings.
package reading

import (
	"encoding/json"

	"github.com/go-playground/validator/v10"
)

// Reading uses a pointer for TempC so that "missing" and "zero" stay different.
type Reading struct {
	Station string   `json:"station" validate:"required" jsonschema:"Station code"`
	TempC   *float64 `json:"temp_c" validate:"required,gte=-90,lte=60" jsonschema:"Air temperature in Celsius"`
	Status  string   `json:"status" validate:"oneof=ok suspect"`
	Note    string   `json:"note,omitempty"`
}

var validate = validator.New(validator.WithRequiredStructEnabled())

// Parse decodes, then validates. Go keeps these as two separate steps.
func Parse(data []byte) (*Reading, error) {
	var r Reading
	if err := json.Unmarshal(data, &r); err != nil {
		return nil, err
	}
	if err := validate.Struct(r); err != nil {
		return nil, err
	}
	return &r, nil
}
