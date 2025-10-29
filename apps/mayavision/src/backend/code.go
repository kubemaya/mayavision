package main

import (
    "os/exec"
    "log"
)

func runCode(file string, hex_color string, delta_h string, delta_s string, delta_v string) string {
    out, _ := exec.Command("python3","code.py","--image_source=" + file, "--hex_color=" + hex_color,"--delta_h="+delta_h,"--delta_s="+delta_s,"--delta_v="+delta_v).CombinedOutput()
    log.Println(string(out))
	return string(out)
}