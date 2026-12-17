const canvas = document.querySelector("#duck-scene");
const context = canvas.getContext("2d");
const statusMessage = document.querySelector("#scene-status");
const controls = document.querySelector(".controls");

const spritePaths = {
  real: {
    walk1: "./assets/real_walk1.png",
    walk2: "./assets/real_walk2.png",
    flap: "./assets/real_flap.png",
    bob: "./assets/real_bob.png",
    dash: "./assets/real_charge.png",
  },
  blanco: {
    walk1: "./assets/blanco_walk1.png",
    walk2: "./assets/blanco_walk2.png",
    flap: "./assets/blanco_flap.png",
    bob: "./assets/blanco_bob.png",
    dash: "./assets/blanco_walk1.png",
  },
  egg: { idle: "./assets/huevo.png" },
};

const sprites = {};
const ducks = [];
const objects = [];
const duckSize = 84;

let sceneWidth = 0;
let sceneHeight = 0;
let lastFrame = 0;
let paused = false;

function setStatus(message) {
  statusMessage.textContent = message;
}

function loadImage(path) {
  return new Promise((resolve, reject) => {
    const image = new Image();
    image.onload = () => resolve(image);
    image.onerror = () => reject(new Error(`No se pudo cargar ${path}`));
    image.src = path;
  });
}

async function loadSprites() {
  const entries = Object.entries(spritePaths);
  await Promise.all(
    entries.map(async ([group, frames]) => {
      sprites[group] = {};
      await Promise.all(
        Object.entries(frames).map(async ([frame, path]) => {
          sprites[group][frame] = await loadImage(path);
        }),
      );
    }),
  );
}

function makeDuck(kind, xRatio, yRatio, direction) {
  return {
    kind,
    x: sceneWidth * xRatio,
    y: sceneHeight * yRatio,
    yRatio,
    direction,
    speed: 28 + Math.random() * 22,
    frame: 0,
    frameElapsed: 0,
    action: "walk",
    actionRemaining: 0,
    nextAction: 1.5 + Math.random() * 2.5,
    phase: Math.random() * Math.PI * 2,
  };
}

function resizeScene() {
  const bounds = canvas.getBoundingClientRect();
  const pixelRatio = Math.min(window.devicePixelRatio || 1, 2);

  sceneWidth = bounds.width;
  sceneHeight = bounds.height;
  canvas.width = Math.round(sceneWidth * pixelRatio);
  canvas.height = Math.round(sceneHeight * pixelRatio);
  context.setTransform(pixelRatio, 0, 0, pixelRatio, 0, 0);
  context.imageSmoothingEnabled = false;

  if (ducks.length === 0) {
    ducks.push(
      makeDuck("real", 0.16, 0.66, 1),
      makeDuck("blanco", 0.58, 0.76, -1),
    );
    return;
  }

  for (const duck of ducks) {
    duck.x = Math.min(duck.x, Math.max(0, sceneWidth - duckSize));
    duck.y = Math.min(duck.yRatio * sceneHeight, Math.max(0, sceneHeight - duckSize));
  }
}

function startAction(duck, action, duration) {
  duck.action = action;
  duck.actionRemaining = duration;
}

function chooseNextAction(duck) {
  const roll = Math.random();

  if (roll < 0.24) {
    startAction(duck, "flap", 0.9);
  } else if (roll < 0.44) {
    startAction(duck, "bob", 1.1);
  } else if (roll < 0.57) {
    startAction(duck, "dash", 0.65);
    duck.direction = Math.random() < 0.5 ? -1 : 1;
  } else {
    startAction(duck, "walk", 0);
    duck.speed = 28 + Math.random() * 22;
    if (Math.random() < 0.6) {
      duck.direction = Math.random() < 0.5 ? -1 : 1;
    }
  }

  duck.nextAction = 2.5 + Math.random() * 3.5;
}

function updateDuck(duck, deltaSeconds, elapsedSeconds) {
  duck.frameElapsed += deltaSeconds;
  if (duck.frameElapsed >= 0.22) {
    duck.frame = 1 - duck.frame;
    duck.frameElapsed = 0;
  }

  if (duck.actionRemaining > 0) {
    duck.actionRemaining -= deltaSeconds;
    if (duck.actionRemaining <= 0) {
      startAction(duck, "walk", 0);
    }
  } else {
    duck.nextAction -= deltaSeconds;
    if (duck.nextAction <= 0) {
      chooseNextAction(duck);
    }
  }

  const speed = duck.action === "dash" ? duck.speed * 2.6 : duck.speed;
  duck.x += duck.direction * speed * deltaSeconds;

  const rightEdge = Math.max(0, sceneWidth - duckSize);
  if (duck.x <= 0) {
    duck.x = 0;
    duck.direction = 1;
  } else if (duck.x >= rightEdge) {
    duck.x = rightEdge;
    duck.direction = -1;
  }

  duck.y = Math.min(
    Math.max(0, duck.yRatio * sceneHeight + Math.sin(elapsedSeconds * 0.8 + duck.phase) * 5),
    Math.max(0, sceneHeight - duckSize),
  );
}

function drawDuck(duck) {
  const frames = sprites[duck.kind];
  let frameName = duck.frame === 0 ? "walk1" : "walk2";

  if (duck.action === "flap") {
    frameName = duck.frame === 0 ? "flap" : "walk1";
  } else if (duck.action === "bob") {
    frameName = duck.frame === 0 ? "bob" : "walk1";
  } else if (duck.action === "dash") {
    frameName = "dash";
  }

  const image = frames[frameName];
  const bobOffset = duck.action === "bob" ? Math.sin(performance.now() / 90) * 4 : 0;

  context.save();
  context.globalAlpha = 0.16;
  context.fillStyle = "#235b48";
  context.beginPath();
  context.ellipse(duck.x + duckSize / 2, duck.y + duckSize - 5, 28, 6, 0, 0, Math.PI * 2);
  context.fill();
  context.restore();

  context.save();
  if (duck.direction < 0) {
    context.translate(duck.x + duckSize, 0);
    context.scale(-1, 1);
    context.drawImage(image, 0, duck.y + bobOffset, duckSize, duckSize);
  } else {
    context.drawImage(image, duck.x, duck.y + bobOffset, duckSize, duckSize);
  }
  context.restore();
}

function drawObjects() {
  for (const object of objects) {
    const image = sprites[object.kind].idle;
    context.drawImage(image, object.x, object.y, 34, 34);
  }
}

function render(timestamp) {
  if (paused) {
    lastFrame = timestamp;
    return;
  }

  const deltaSeconds = Math.min((timestamp - lastFrame) / 1000, 0.05);
  lastFrame = timestamp;
  const elapsedSeconds = timestamp / 1000;

  context.clearRect(0, 0, sceneWidth, sceneHeight);
  for (const duck of ducks) {
    updateDuck(duck, deltaSeconds, elapsedSeconds);
    drawDuck(duck);
  }
  drawObjects();
  requestAnimationFrame(render);
}

function activateDucks(action) {
  for (const duck of ducks) {
    startAction(duck, action, action === "flap" ? 1.1 : 1.3);
  }
}

function layEgg() {
  const duck = ducks.find((candidate) => candidate.kind === "blanco");
  if (!duck) {
    setStatus("No hay una pata en el estanque para poner el huevo.");
    return;
  }

  objects.push({
    kind: "egg",
    x: Math.min(Math.max(0, duck.x + duckSize * 0.42), sceneWidth - 34),
    y: Math.min(sceneHeight - 38, duck.y + duckSize - 30),
  });
  setStatus("¡La pata puso un huevo! Tócalo para recogerlo.");
}

function handleSceneTap(event) {
  const bounds = canvas.getBoundingClientRect();
  const x = event.clientX - bounds.left;
  const y = event.clientY - bounds.top;

  const objectIndex = objects.findIndex(
    (object) => x >= object.x && x <= object.x + 34 && y >= object.y && y <= object.y + 34,
  );
  if (objectIndex >= 0) {
    const [object] = objects.splice(objectIndex, 1);
    setStatus(object.kind === "egg" ? "¡Huevo recogido!" : "¡Estanque limpio!");
    return;
  }

  const duck = [...ducks].reverse().find(
    (candidate) =>
      x >= candidate.x &&
      x <= candidate.x + duckSize &&
      y >= candidate.y &&
      y <= candidate.y + duckSize,
  );
  if (duck) {
    startAction(duck, "flap", 0.9);
    setStatus(duck.kind === "real" ? "¡Cuac! Tocaste al pato real." : "¡Cuac! Tocaste a la pata blanca.");
  }
}

controls.addEventListener("click", (event) => {
  const button = event.target.closest("button[data-action]");
  if (!button) {
    return;
  }

  switch (button.dataset.action) {
    case "flap":
      activateDucks("flap");
      setStatus("¡Aleteo para todos!");
      break;
    case "bob":
      activateDucks("bob");
      setStatus("Los patos te saludan.");
      break;
    case "egg":
      layEgg();
      break;
    case "clean":
      objects.length = 0;
      setStatus("El estanque está limpio.");
      break;
    default:
      setStatus("Acción no reconocida.");
  }
});

canvas.addEventListener("pointerup", handleSceneTap);
window.addEventListener("resize", resizeScene);

resizeScene();
loadSprites()
  .then(() => {
    setStatus("Toca un pato para hacerlo aletear.");
    requestAnimationFrame(render);
  })
  .catch((error) => {
    setStatus(`No se pudo iniciar la animación: ${error.message}`);
    console.error(error);
  });
