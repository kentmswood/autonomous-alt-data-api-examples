/**
 * Basic usage examples for Autonomous Alt-Data API Factory
 * Node.js examples for all three endpoints
 */

const https = require('https');

// API Configuration
const API_BASE_URL = 'autonomous-alt-data-api-factory.p.rapidapi.com';
const API_KEY = process.env.RAPIDAPI_KEY || 'your-api-key-here'; // Set via environment variable

const HEADERS = {
    'X-RapidAPI-Key': API_KEY,
    'X-RapidAPI-Host': 'autonomous-alt-data-api-factory.p.rapidapi.com'
};

/**
 * Make API request
 */
function makeRequest(path, params = {}) {
    return new Promise((resolve, reject) => {
        const queryString = new URLSearchParams(params).toString();
        const url = `https://${API_BASE_URL}${path}${queryString ? '?' + queryString : ''}`;
        
        const options = {
            hostname: API_BASE_URL,
            path: `${path}${queryString ? '?' + queryString : ''}`,
            method: 'GET',
            headers: HEADERS
        };
        
        const req = https.request(options, (res) => {
            let data = '';
            
            res.on('data', (chunk) => {
                data += chunk;
            });
            
            res.on('end', () => {
                try {
                    const jsonData = JSON.parse(data);
                    resolve(jsonData);
                } catch (e) {
                    reject(new Error('Invalid JSON response'));
                }
            });
        });
        
        req.on('error', (error) => {
            reject(error);
        });
        
        req.end();
    });
}

/**
 * Get cloud GPU prices
 */
async function getCloudGPUPrices(options = {}) {
    const { provider, region, gpu_type, limit = 10 } = options;
    
    const params = { limit };
    if (provider) params.provider = provider;
    if (region) params.region = region;
    if (gpu_type) params.gpu_type = gpu_type;
    
    try {
        const data = await makeRequest('/v1/cloud-gpu/prices', params);
        
        if (data.success) {
            console.log(`✅ Found ${data.total} GPU price records`);
            data.data.forEach(item => {
                console.log(`  ${item.provider} - ${item.instance_type}: $${item.price_per_hour}/hour (${item.gpu_type}, ${item.gpu_count} GPUs)`);
            });
            return data;
        } else {
            console.log(`❌ Request failed: ${data.message || 'Unknown error'}`);
            return null;
        }
    } catch (error) {
        console.error(`❌ Error: ${error.message}`);
        return null;
    }
}

/**
 * Get GPU supply information
 */
async function getGPUSupply(options = {}) {
    const { gpu_model, availability, supplier, limit = 10 } = options;
    
    const params = { limit };
    if (gpu_model) params.gpu_model = gpu_model;
    if (availability) params.availability = availability;
    if (supplier) params.supplier = supplier;
    
    try {
        const data = await makeRequest('/v1/gpu-supply', params);
        
        if (data.success) {
            console.log(`✅ Found ${data.total} GPU supply records`);
            data.data.forEach(item => {
                console.log(`  ${item.gpu_model}: ${item.availability}`);
                if (item.price_usd) {
                    console.log(`    Price: $${item.price_usd.toLocaleString()}`);
                }
                if (item.lead_time_days) {
                    console.log(`    Lead time: ${item.lead_time_days} days`);
                }
            });
            return data;
        } else {
            console.log(`❌ Request failed: ${data.message || 'Unknown error'}`);
            return null;
        }
    } catch (error) {
        console.error(`❌ Error: ${error.message}`);
        return null;
    }
}

/**
 * Get AI jobs
 */
async function getAIJobs(options = {}) {
    const { company, location, job_type, experience_level, salary_min, limit = 10 } = options;
    
    const params = { limit };
    if (company) params.company = company;
    if (location) params.location = location;
    if (job_type) params.job_type = job_type;
    if (experience_level) params.experience_level = experience_level;
    if (salary_min) params.salary_min = salary_min;
    
    try {
        const data = await makeRequest('/v1/ai-jobs', params);
        
        if (data.success) {
            console.log(`✅ Found ${data.total} AI job postings`);
            data.data.forEach(job => {
                console.log(`  ${job.company} - ${job.job_title}`);
                console.log(`    Location: ${job.location}`);
                if (job.salary_min && job.salary_max) {
                    console.log(`    Salary: $${job.salary_min.toLocaleString()} - $${job.salary_max.toLocaleString()}`);
                }
            });
            return data;
        } else {
            console.log(`❌ Request failed: ${data.message || 'Unknown error'}`);
            return null;
        }
    } catch (error) {
        console.error(`❌ Error: ${error.message}`);
        return null;
    }
}

/**
 * Main function - run examples
 */
async function main() {
    console.log('='.repeat(60));
    console.log('Autonomous Alt-Data API Factory - Basic Usage Examples');
    console.log('='.repeat(60));
    console.log();
    
    // Example 1: Get AWS GPU prices
    console.log('📊 Example 1: Get AWS GPU Prices');
    console.log('-'.repeat(60));
    await getCloudGPUPrices({ provider: 'AWS', limit: 5 });
    console.log();
    
    // Example 2: Get A100 GPU prices
    console.log('📊 Example 2: Get A100 GPU Prices');
    console.log('-'.repeat(60));
    await getCloudGPUPrices({ gpu_type: 'A100', limit: 10 });
    console.log();
    
    // Example 3: Check GPU supply
    console.log('📦 Example 3: Check GPU Supply');
    console.log('-'.repeat(60));
    await getGPUSupply({ availability: 'in_stock', limit: 5 });
    console.log();
    
    // Example 4: Get AI jobs
    console.log('💼 Example 4: Get AI Jobs (Senior Level)');
    console.log('-'.repeat(60));
    await getAIJobs({ experience_level: 'senior', salary_min: 150000, limit: 5 });
    console.log();
    
    console.log('='.repeat(60));
    console.log('✅ Examples completed!');
    console.log('='.repeat(60));
}

// Run examples
if (require.main === module) {
    main().catch(console.error);
}

module.exports = {
    getCloudGPUPrices,
    getGPUSupply,
    getAIJobs
};

