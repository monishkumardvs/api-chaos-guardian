const express = require('express');
const cors = require('cors');
const bodyParser = require('body-parser');

const app = express();
const PORT = 3000;

app.use(cors());
app.use(bodyParser.json());

// In-memory data
const users = [
    { id: 1, name: "Alice", email: "alice@example.com", phone: "123-456-7890" },
    { id: 2, name: "Bob", email: "bob@example.com" }
];

const posts = [
    { id: 1, title: "Hello World", content: "First post", authorId: 1 }
];

const comments = [
    { id: 1, postId: 1, text: "Great post!", authorId: 2 }
];

// Routes
app.get('/', (req, res) => {
    res.json({ message: "API Chaos Guardian Demo API is running!" });
});

app.get('/users', (req, res) => {
    res.json(users);
});

app.get('/posts', (req, res) => {
    res.json(posts);
});

app.get('/comments', (req, res) => {
    res.json(comments);
});

// Start server
app.listen(PORT, () => {
    console.log(`Demo API running at http://localhost:${PORT}`);
});
