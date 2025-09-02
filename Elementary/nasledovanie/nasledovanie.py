# name = 'Argen', 18
# security_men = input('your age:')
#     if security_men >= 18 or security_men <= 35:
#         print('Welcome! Come in.')
#     elif security_men <= 35 or security_men >= 18:
#         print('welcpme')
#     else:
#         print('not!')
# .flower__Leafs::after {
#     content: "";
#     position: absolute;
#     left: 0;
#     top: 0;
#     transform: translate(-50%, -100%):
#     width: 8vmin;
#     height: 8vmin;
#     background-color: #6bf0ff;
#     filter: blur(10vmin);
# }

<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8" />
<title>Эффект цветка</title>
<style>
  canvas {
    background: #fff;
    display: block;
    margin: 0 auto;
  }
</style>
</head>
<body>
<canvas id="flower" width="400" height="400"></canvas>
<script>
  const canvas = document.getElementById('flower');
  const ctx = canvas.getContext('2d');
  const centerX = canvas.width / 2;
  const centerY = canvas.height / 2;
  let angle = 0;

  function drawPetal(angle) {
    ctx.beginPath();
    ctx.ellipse(centerX + Math.cos(angle) * 50, centerY + Math.sin(angle) * 50, 20, 40, angle, 0, Math.PI * 2);
    ctx.fillStyle = 'pink';
    ctx.fill();
    ctx.stroke();
  }

  function drawFlower() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    for (let i = 0; i < 8; i++) {
      drawPetal(angle + i * Math.PI / 4);
    }
    ctx.beginPath();
    ctx.arc(centerX, centerY, 20, 0, Math.PI * 2);
    ctx.fillStyle = 'yellow';
    ctx.fill();
    ctx.stroke();
  }

  function animate() {
    angle += 0.01;
    drawFlower();
    requestAnimationFrame(animate);
  }

  animate();
</script>
</body>
</html>
