package main

import (
	"encoding/json"
	"fmt"
	"os"

	"reading"
)

// plainReading is the struct most people write first: no pointer, no checks.
type plainReading struct {
	Station string  `json:"station"`
	TempC   float64 `json:"temp_c"`
	Status  string  `json:"status"`
	Note    string  `json:"note,omitempty"`
}

func main() {
	data, err := os.ReadFile("../cases.json")
	if err != nil {
		panic(err)
	}
	var cases []struct{ Name, JSON string }
	if err := json.Unmarshal(data, &cases); err != nil {
		panic(err)
	}
	plain, checked := map[string]any{}, map[string]any{}
	for _, c := range cases {
		plain[c.Name], checked[c.Name] = nil, nil
		var p plainReading
		if json.Unmarshal([]byte(c.JSON), &p) == nil {
			plain[c.Name] = p
		}
		if r, err := reading.Parse([]byte(c.JSON)); err == nil {
			checked[c.Name] = r
		}
	}
	out, _ := json.Marshal(map[string]any{"encoding/json": plain, "encoding/json + validator": checked})
	fmt.Println(string(out))
}
