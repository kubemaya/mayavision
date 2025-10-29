package main

import (
    "net/http"
	"fmt"
    "github.com/gin-gonic/gin"
	"github.com/gin-contrib/static"
)

func main() {
    router := gin.Default()
    router.MaxMultipartMemory = 8 << 20  // 8 MiB
    gin.SetMode(gin.DebugMode)
    router.Use(gin.Logger())

    router.GET("/_health", func(c *gin.Context) {
        c.JSON(http.StatusOK, gin.H{
            "message": "OK",
        })
    })

    router.POST("/upload", UploadHandler)


    router.Use(static.Serve("/", static.LocalFile("../frontend/dist/spa", true)))
    router.Use(static.Serve("/output", static.LocalFile("./output", true)))

	router.NoRoute(func(c *gin.Context) {
		fmt.Printf("%s doesn't exists, redirect on /\n", c.Request.URL.Path)
		c.Redirect(http.StatusMovedPermanently, "/")
	})

    // Listen and serve on 0.0.0.0:8080
    router.Run(":8080")
}