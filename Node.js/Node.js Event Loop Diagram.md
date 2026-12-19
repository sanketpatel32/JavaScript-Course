# Node.js event loop walkthrough

Trace this example as a CommonJS script.

```js
console.log("start");
setTimeout(() => console.log("timer"), 0);
Promise.resolve().then(() => console.log("promise"));
process.nextTick(() => console.log("tick"));
console.log("end");
```

```text
Current script       start -> end
Next tick queue      tick
Promise microtasks   promise
Timers               timer
```

The timer becomes eligible after its delay. The callback still has to wait for the current work to finish. This trace is specific to the example. Module evaluation in ESM can change the relative order of the tick and promise callbacks.

[More on the event loop](Node%20Event%20Loop.md)
