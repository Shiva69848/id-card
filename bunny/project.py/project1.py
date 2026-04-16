<!DOCTYPE html>
<html>
<head>
    <title>Weather Dashboard</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        body {
            font-family: Arial;
            text-align: center;
            background: #f4f4f4;
        }
        .container {
            width: 80%;
            margin: auto;
        }
        canvas {
            background: white;
            margin: 20px;
            padding: 10px;
            border-radius: 10px;
        }
    </style>
</head>
<body>

<h2>Weather Data Dashboard</h2>

<div class="container">
    <canvas id="tempChart"></canvas>
    <canvas id="humidityChart"></canvas>
    <canvas id="rainChart"></canvas>
</div>

<script>
const days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];

const temperature = [30, 32, 31, 29, 28, 27, 26];
const humidity = [60, 65, 70, 75, 80, 78, 74];
const rainfall = [5, 0, 2, 10, 15, 7, 3];

// Temperature Chart
new Chart(document.getElementById("tempChart"), {
    type: "line",
    data: {
        labels: days,
        datasets: [{
            label: "Temperature (°C)",
            data: temperature,
            borderColor: "red",
            fill: false
        }]
    }
});

// Humidity Chart
new Chart(document.getElementById("humidityChart"), {
    type: "bar",
    data: {
        labels: days,
        datasets: [{
            label: "Humidity (%)",
            data: humidity,
            backgroundColor: "blue"
        }]
    }
});

// Rainfall Chart
new Chart(document.getElementById("rainChart"), {
    type: "line",
    data: {
        labels: days,
        datasets: [{
            label: "Rainfall (mm)",
            data: rainfall,
            borderColor: "green",
            fill: false
        }]
    }
});
</script>

</body>
</html>