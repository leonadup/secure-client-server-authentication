# Secure Client–Server Authentication (PKI Basics)

## Objective
This project demonstrates the basic concept of secure authentication between a client and a server using PKI principles.

## Context
This project was inspired by my internship at Enedis, where I worked on the migration of network routers to a new PKI.

## How it works
- The server listens for incoming connections.
- The client connects and sends a message along with a simulated certificate.
- The server verifies the certificate and accepts or rejects the connection.

## Technologies
- Python
- Sockets
- Basic authentication logic

## What I learned
- Basic client–server communication
- Fundamentals of authentication and PKI
- Network security concepts

## Design choices
- I chose to implement a simple authentication mechanism to better understand how client–server communication works.
- The certificate validation is intentionally basic, as this project focuses on learning concepts rather than real-world security.
- In the future, this project could be improved by using real certificates and encryption mechanisms.
