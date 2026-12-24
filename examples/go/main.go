package main

import (
	"encoding/json"
	"fmt"
	"os"

	"github.com/go-playground/validator/v10"
	"github.com/google/jsonschema-go/jsonschema"
)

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

func main() {
	if len(os.Args) > 1 && os.Args[1] == "conformance" {
		conformance()
		return
	}
	r, err := Parse([]byte(`{"station": "LHR", "temp_c": 12.5, "status": "ok"}`))
	fmt.Println(r.Station, *r.TempC, r.Status, err)

	_, err = Parse([]byte(`{"station": "LHR", "temp_c": 999, "status": "broken"}`))
	fmt.Println(err)

	schema, err := jsonschema.For[Reading](nil)
	if err != nil {
		panic(err)
	}
	fmt.Println("required:", schema.Required)
}
