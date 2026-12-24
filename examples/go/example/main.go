package main

import (
	"fmt"
	"log"

	"github.com/google/jsonschema-go/jsonschema"

	"reading"
)

func main() {
	r, err := reading.Parse([]byte(`{"station": "LHR", "temp_c": 12.5, "status": "ok"}`))
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(r.Station, *r.TempC, r.Status)

	_, err = reading.Parse([]byte(`{"station": "LHR", "temp_c": 999, "status": "broken"}`))
	fmt.Println(err)

	schema, err := jsonschema.For[reading.Reading](nil)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println("required:", schema.Required)
}
