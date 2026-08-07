package main

import (
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"github.com/gorilla/websocket"
)

var upgrader = websocket.Upgrader{
	CheckOrigin: func(r *http.Request) bool { return true },
}

// Player input structure
type UserInput struct {
	Action string `json:"action"`
}

func handleWebSocket(w http.ResponseWriter, r *http.Request) {
	conn, err := upgrader.Upgrade(w, r, nil)
	if err != nil {
		log.Println("Upgrade Error:", err)
		return
	}
	defer conn.Close()

	log.Println("🎮 Player Connected to Arcade Arena!")

	for {
		var input UserInput
		err := conn.ReadJSON(&input)
		if err != nil {
			log.Println("Player Disconnected:", err)
			break
		}

		// Dummy state generator (Browser UI & WebSocket verify karne ke liye)
		mockState := map[string]interface{}{
			"human": map[string]interface{}{"x": 300, "y": 400, "color": "#00ffcc"},
			"agents": []map[string]interface{}{
				{"x": 200, "y": 150, "color": "#ff0055", "ghostX": 220, "ghostY": 180},
				{"x": 400, "y": 150, "color": "#ffaa00", "ghostX": 380, "ghostY": 180},
			},
		}

		if err := conn.WriteJSON(mockState); err != nil {
			break
		}
	}
}

func main() {
	// Web folder se Arcade UI serve karo
	fs := http.FileServer(http.Dir("./web"))
	http.Handle("/", fs)
	http.HandleFunc("/ws", handleWebSocket)

	fmt.Println("🚀 Cognitive Arcade Server running at http://localhost:8080")
	if err := http.ListenAndServe(":8080", nil); err != nil {
		log.Fatal("Server Error:", err)
	}
}
