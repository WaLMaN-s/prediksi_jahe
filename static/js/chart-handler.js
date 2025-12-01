// Chart handler for Ginger Price Prediction Application
class ChartHandler {
    constructor() {
        this.charts = {};
    }

    // Create a line chart for price trends
    createPriceTrendChart(canvasId, data) {
        const ctx = document.getElementById(canvasId).getContext('2d');
        
        if (this.charts[canvasId]) {
            this.charts[canvasId].destroy();
        }
        
        this.charts[canvasId] = new Chart(ctx, {
            type: 'line',
            data: {
                labels: data.labels,
                datasets: [{
                    label: 'Harga Jahe (Rp/kg)',
                    data: data.values,
                    borderColor: '#22c55e',
                    backgroundColor: 'rgba(34, 197, 94, 0.1)',
                    tension: 0.4,
                    fill: true
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        display: true
                    }
                },
                scales: {
                    y: {
                        beginAtZero: false
                    }
                }
            }
        });
    }

    // Create a bar chart for predictions
    createPredictionChart(canvasId, data) {
        const ctx = document.getElementById(canvasId).getContext('2d');
        
        if (this.charts[canvasId]) {
            this.charts[canvasId].destroy();
        }
        
        this.charts[canvasId] = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: data.labels,
                datasets: [{
                    label: 'Prediksi Harga (Rp)',
                    data: data.values,
                    backgroundColor: '#f59e0b',
                    borderColor: '#d97706',
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        display: true
                    }
                }
            }
        });
    }

    // Create a scatter plot for correlations
    createCorrelationChart(canvasId, data) {
        const ctx = document.getElementById(canvasId).getContext('2d');
        
        if (this.charts[canvasId]) {
            this.charts[canvasId].destroy();
        }
        
        this.charts[canvasId] = new Chart(ctx, {
            type: 'scatter',
            data: {
                datasets: [{
                    label: data.label,
                    data: data.points,
                    backgroundColor: data.color || 'rgba(34, 197, 94, 0.6)'
                }]
            },
            options: {
                responsive: true,
                scales: {
                    x: {
                        title: {
                            display: true,
                            text: data.xLabel
                        }
                    },
                    y: {
                        title: {
                            display: true,
                            text: data.yLabel
                        }
                    }
                }
            }
        });
    }

    // Create a doughnut chart for factor influence
    createInfluenceChart(canvasId, data) {
        const ctx = document.getElementById(canvasId).getContext('2d');
        
        if (this.charts[canvasId]) {
            this.charts[canvasId].destroy();
        }
        
        this.charts[canvasId] = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: data.labels,
                datasets: [{
                    data: data.values,
                    backgroundColor: [
                        '#22c55e',
                        '#f59e0b',
                        '#92400e',
                        '#6b7280'
                    ],
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }

    // Update an existing chart with new data
    updateChart(canvasId, newData) {
        if (this.charts[canvasId]) {
            this.charts[canvasId].data.datasets[0].data = newData.values;
            if (newData.labels) {
                this.charts[canvasId].data.labels = newData.labels;
            }
            this.charts[canvasId].update();
        }
    }

    // Destroy a chart to free up resources
    destroyChart(canvasId) {
        if (this.charts[canvasId]) {
            this.charts[canvasId].destroy();
            delete this.charts[canvasId];
        }
    }
}

// Initialize the chart handler when the page loads
let chartHandler;

document.addEventListener('DOMContentLoaded', function() {
    chartHandler = new ChartHandler();
    
    // Example: Load initial charts if data is available
    if (window.loadInitialCharts) {
        window.loadInitialCharts();
    }
});