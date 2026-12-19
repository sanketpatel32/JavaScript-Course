# Express middleware template

Mount this middleware before routes that accept a JSON body. Scope it to routes that really require JSON.

```js
function requireJson(req, res, next) {
  if (!req.is("application/json")) {
    return res.status(415).json({ error: "Send JSON" });
  }
  next();
}

app.post("/notes", requireJson, express.json(), createNote);
```

The rejected request ends before parsing. On success, the parser populates `req.body` and the handler must still validate its fields. Passing a media type check says nothing about whether the request is authorized.

Try a plain text body, malformed JSON and valid JSON. Identify the first layer that can reject each request.
