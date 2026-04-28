const express = require('express');
const Order = require('../models/Order');
const Cart = require('../models/Cart');
const User = require('../models/User');
const auth = require('../middleware/auth');
const Razorpay = require('razorpay');

const razorpay = new Razorpay({
  key_id: process.env.RAZORPAY_KEY_ID,
  key_secret: process.env.RAZORPAY_KEY_SECRET,
});

const router = express.Router();

// Create order
router.post('/', auth, async (req, res) => {
  try {
    const cart = await Cart.findOne({ user: req.user }).populate('items.product');
    if (!cart || cart.items.length === 0) return res.status(400).json({ message: 'Cart is empty' });
    const items = cart.items.map(item => ({
      product: item.product._id,
      quantity: item.quantity,
      price: item.product.price
    }));
    const totalAmount = items.reduce((total, item) => total + item.price * item.quantity, 0);
    const order = new Order({ user: req.user, items, totalAmount });
    await order.save();
    // Clear cart
    cart.items = [];
    await cart.save();
    res.status(201).json(order);
  } catch (err) {
    res.status(500).json({ message: err.message });
  }
});

// Get user orders
router.get('/', auth, async (req, res) => {
  try {
    const orders = await Order.find({ user: req.user }).populate('items.product');
    res.json(orders);
  } catch (err) {
    res.status(500).json({ message: err.message });
  }
});

// Get all orders (admin)
router.get('/admin/all', auth, async (req, res) => {
  try {
    const user = await User.findById(req.user);
    if (!user.isAdmin) return res.status(403).json({ message: 'Access denied' });
    const orders = await Order.find().populate('user', 'name email').populate('items.product');
    res.json(orders);
  } catch (err) {
    res.status(500).json({ message: err.message });
  }
});

// Update order status (admin)
router.put('/:id', auth, async (req, res) => {
  try {
    const user = await User.findById(req.user);
    if (!user.isAdmin) return res.status(403).json({ message: 'Access denied' });
    const { status } = req.body;
    const order = await Order.findByIdAndUpdate(req.params.id, { status }, { new: true });
    if (!order) return res.status(404).json({ message: 'Order not found' });
    res.json(order);
  } catch (err) {
    res.status(500).json({ message: err.message });
  }
});

// Create payment order
router.post('/payment', auth, async (req, res) => {
  const { amount } = req.body;
  const options = {
    amount: amount * 100, // amount in paisa
    currency: 'INR',
    receipt: 'order_rcptid_' + Date.now()
  };
  try {
    const order = await razorpay.orders.create(options);
    res.json(order);
  } catch (err) {
    res.status(500).json({ message: err.message });
  }
});

// Update order with payment ID
router.put('/payment/:id', auth, async (req, res) => {
  const { paymentId } = req.body;
  try {
    const order = await Order.findByIdAndUpdate(req.params.id, { paymentId, status: 'paid' }, { new: true });
    if (!order) return res.status(404).json({ message: 'Order not found' });
    res.json(order);
  } catch (err) {
    res.status(500).json({ message: err.message });
  }
});

module.exports = router;