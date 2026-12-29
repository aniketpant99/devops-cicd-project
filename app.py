from flask import Flask, jsonify
import socket

app = Flask(__name__)

@app.route("/")
def home():
	return jsonify({
		"application": "AWS Devops CICD Project",
		"version": "1.1",
		"message": "Application deployed sucessfully!",
		"hostname": socket.gethostname(),
		"status": "Running"
	})

@app.route("/health")
def health():
	return jsonify({
		"status": "healthy"
	}), 200

@app.route("/about")
def about():
	return jsonify({
		"project": "GIT + JENKINS + DOCKER + KUBERNETES",
		"platform": "AWS"
	})

if __name__=="__main__":
	app.run(host="0.0.0.0",port=5000)

