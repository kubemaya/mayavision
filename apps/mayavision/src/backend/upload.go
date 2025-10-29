package main

import (
    "os"
    "log"
    "time"
    "github.com/gin-gonic/gin"
    "net/http"
    "strconv"
    "encoding/json"
)

// UploadHandler handles POST /upload and saves the uploaded file to a directory
func UploadHandler(c *gin.Context) {
    file, _ := c.FormFile("file")
    log.Println(file.Filename)

    // Get extra parameters
    hex_color := c.PostForm("hex_color")
    delta_h := c.PostForm("delta_h")
    delta_s := c.PostForm("delta_s")
    delta_v := c.PostForm("delta_v")

    // Upload the file to specific dst.
    // Get upload directory from environment variable or use default
    DEST_UPLOAD := os.Getenv("DEST_UPLOAD")
    if DEST_UPLOAD == "" {
        DEST_UPLOAD = "./tmp/"
    }

    // Generate last 4 digits of timestamp as string
    ts := strconv.FormatInt(time.Now().Unix(), 10)
    last4 := ts
    if len(ts) > 4 {
        last4 = ts[len(ts)-4:]
    }
    filename := "photo-" + last4 + ".png"

    c.SaveUploadedFile(file, DEST_UPLOAD+filename)
    //log.Println(gps,color)

    result := runCode(DEST_UPLOAD+filename, hex_color, delta_h, delta_s, delta_v)
    log.Println(result)
    var resultData map[string]interface{}
    if err := json.Unmarshal([]byte(result), &resultData); err != nil {
        resultData = map[string]interface{}{
            "output": result,
            "error": "Failed to parse analysis output as JSON",
        }
    }

    c.JSON(http.StatusOK, gin.H{
        "data": resultData,
        "color": hex_color,
        "filename": filename,
    })   
}