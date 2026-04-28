# MERN E-commerce Website

A full-stack e-commerce application built with MERN stack (MongoDB, Express.js, React.js, Node.js).

## Features

- User Authentication (JWT)
- Add to Cart (State Management with Context API and useReducer)
- Order Management
- Payment Integration (Razorpay)
- Admin Dashboard
- Responsive Design

## Installation

1. Clone the repository
2. Install backend dependencies: `cd backend && npm install`
3. Install frontend dependencies: `cd frontend && npm install`
4. Set up environment variables (see .env files)
5. Start MongoDB
6. Run backend: `cd backend && npm start`
7. Run frontend: `cd frontend && npm start`

## Environment Variables

### Backend (.env)
- MONGO_URI
- JWT_SECRET
- RAZORPAY_KEY_ID
- RAZORPAY_KEY_SECRET
- PORT

### Frontend (.env)
- REACT_APP_RAZORPAY_KEY_ID

## Usage

- Register/Login as user
- Browse products, add to cart
- Checkout with Razorpay
- Admin can manage orders and products