// CSV handler for Ginger Price Prediction Application
class CsvHandler {
    constructor() {
        this.supportedTypes = [
            'text/csv',
            'application/vnd.ms-excel',
            'text/plain'
        ];
    }

    // Validate uploaded file
    validateFile(file) {
        if (!this.supportedTypes.includes(file.type)) {
            return {
                valid: false,
                message: 'Format file tidak didukung. Harap unggah file CSV.'
            };
        }

        if (file.size > 10 * 1024 * 1024) { // 10MB limit
            return {
                valid: false,
                message: 'File terlalu besar. Maksimal 10MB.'
            };
        }

        return { valid: true };
    }

    // Parse CSV file
    parseCsv(file) {
        return new Promise((resolve, reject) => {
            const reader = new FileReader();
            
            reader.onload = (e) => {
                try {
                    const csv = e.target.result;
                    const lines = csv.split('\n');
                    const headers = lines[0].split(',').map(header => header.trim());
                    
                    const data = [];
                    for (let i = 1; i < lines.length; i++) {
                        const line = lines[i].trim();
                        if (line) {
                            const values = line.split(',');
                            const row = {};
                            
                            headers.forEach((header, index) => {
                                row[header] = values[index] ? values[index].trim() : '';
                            });
                            
                            data.push(row);
                        }
                    }
                    
                    resolve({
                        headers,
                        data
                    });
                } catch (error) {
                    reject(new Error('Gagal memparse file CSV: ' + error.message));
                }
            };
            
            reader.onerror = () => {
                reject(new Error('Gagal membaca file'));
            };
            
            reader.readAsText(file);
        });
    }

    // Upload CSV file to server
    async uploadCsv(file, endpoint = '/upload-csv') {
        const validation = this.validateFile(file);
        if (!validation.valid) {
            throw new Error(validation.message);
        }

        const formData = new FormData();
        formData.append('file', file);

        try {
            const response = await fetch(endpoint, {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                throw new Error('Gagal mengunggah file: ' + response.statusText);
            }

            return await response.json();
        } catch (error) {
            throw new Error('Terjadi kesalahan saat mengunggah file: ' + error.message);
        }
    }

    // Process CSV data for charts
    processChartData(csvData, config) {
        const { xColumn, yColumn, chartType = 'line' } = config;
        
        if (!csvData.data || csvData.data.length === 0) {
            throw new Error('Data CSV kosong');
        }

        const labels = csvData.data.map(row => row[xColumn]);
        const values = csvData.data.map(row => parseFloat(row[yColumn]));

        return {
            labels,
            values,
            chartType
        };
    }

    // Export data to CSV format
    exportToCsv(data, filename = 'data.csv') {
        if (!data || data.length === 0) {
            throw new Error('Tidak ada data untuk diekspor');
        }

        // Create headers from the first object's keys
        const headers = Object.keys(data[0]);
        const csvContent = [
            headers.join(','),
            ...data.map(row => headers.map(header => row[header]).join(','))
        ].join('\n');

        // Create download link
        const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
        const link = document.createElement('a');
        const url = URL.createObjectURL(blob);

        link.setAttribute('href', url);
        link.setAttribute('download', filename);
        link.style.visibility = 'hidden';

        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
    }

    // Format CSV data for display in table
    formatForTable(csvData) {
        if (!csvData.data || csvData.data.length === 0) {
            return { headers: [], rows: [] };
        }

        const headers = csvData.headers || Object.keys(csvData.data[0]);
        const rows = csvData.data;

        return {
            headers,
            rows
        };
    }
}

// Initialize the CSV handler when the page loads
let csvHandler;

document.addEventListener('DOMContentLoaded', function() {
    csvHandler = new CsvHandler();
    
    // Add drag and drop functionality to file inputs
    setupFileDropZones();
});

// Setup drag and drop zones
function setupFileDropZones() {
    const dropZones = document.querySelectorAll('.file-drop-zone');
    
    dropZones.forEach(zone => {
        zone.addEventListener('dragover', (e) => {
            e.preventDefault();
            zone.classList.add('drag-over');
        });
        
        zone.addEventListener('dragleave', () => {
            zone.classList.remove('drag-over');
        });
        
        zone.addEventListener('drop', (e) => {
            e.preventDefault();
            zone.classList.remove('drag-over');
            
            const files = e.dataTransfer.files;
            if (files.length > 0) {
                const fileInput = zone.querySelector('input[type="file"]');
                if (fileInput) {
                    // Trigger the file input's change event with the dropped file
                    const event = new Event('change', { bubbles: true });
                    fileInput.files = files;
                    fileInput.dispatchEvent(event);
                }
            }
        });
    });
}

// Utility function to handle file input changes
function handleFileInput(input, callback) {
    input.addEventListener('change', async function(e) {
        const file = e.target.files[0];
        if (file) {
            try {
                const validation = csvHandler.validateFile(file);
                if (!validation.valid) {
                    alert(validation.message);
                    return;
                }
                
                const csvData = await csvHandler.parseCsv(file);
                if (callback) {
                    callback(csvData, file);
                }
            } catch (error) {
                alert('Error: ' + error.message);
            }
        }
    });
}