/**
 * Cloud GPU Price Comparison Tool
 * Compare GPU prices across different cloud providers
 */

const https = require('https');

const API_BASE_URL = 'autonomous-alt-data-api-factory.p.rapidapi.com';
const API_KEY = process.env.RAPIDAPI_KEY || 'your-api-key-here';

const HEADERS = {
    'X-RapidAPI-Key': API_KEY,
    'X-RapidAPI-Host': 'autonomous-alt-data-api-factory.p.rapidapi.com'
};

function makeRequest(path, params = {}) {
    return new Promise((resolve, reject) => {
        const queryString = new URLSearchParams(params).toString();
        const options = {
            hostname: API_BASE_URL,
            path: `${path}${queryString ? '?' + queryString : ''}`,
            method: 'GET',
            headers: HEADERS
        };
        
        const req = https.request(options, (res) => {
            let data = '';
            res.on('data', (chunk) => { data += chunk; });
            res.on('end', () => {
                try {
                    resolve(JSON.parse(data));
                } catch (e) {
                    reject(new Error('Invalid JSON response'));
                }
            });
        });
        
        req.on('error', reject);
        req.end();
    });
}

async function getAllProviderPrices(gpuType = 'A100', limit = 50) {
    const providers = ['AWS', 'Google Cloud', 'Azure', 'Oracle Cloud'];
    const allPrices = [];
    
    for (const provider of providers) {
        try {
            const data = await makeRequest('/v1/cloud-gpu/prices', {
                provider,
                gpu_type: gpuType,
                limit
            });
            
            if (data.success) {
                allPrices.push(...data.data);
                console.log(`✅ Retrieved ${data.data.length} records from ${provider}`);
            }
        } catch (error) {
            console.log(`❌ Error fetching ${provider}: ${error.message}`);
        }
    }
    
    return allPrices;
}

function comparePrices(prices) {
    // Calculate price per GPU
    const pricesWithPerGPU = prices.map(item => ({
        ...item,
        price_per_gpu: item.price_per_hour / item.gpu_count
    }));
    
    // Sort by price per GPU
    return pricesWithPerGPU.sort((a, b) => a.price_per_gpu - b.price_per_gpu);
}

function findCheapestInstance(prices, minGpus = 1) {
    const filtered = prices.filter(p => p.gpu_count >= minGpus);
    if (filtered.length === 0) {
        return null;
    }
    
    const sorted = comparePrices(filtered);
    return sorted[0];
}

function printComparisonTable(prices, topN = 10) {
    const sorted = comparePrices(prices);
    const top = sorted.slice(0, topN);
    
    console.log(`\n💰 Top ${topN} Cheapest ${top[0]?.gpu_type || 'GPU'} Instances:`);
    console.log('='.repeat(80));
    console.log(`${'Provider':<15} ${'Instance Type':<25} ${'GPUs':<8} ${'Price/Hour':<15} ${'Price/GPU':<15}`);
    console.log('-'.repeat(80));
    
    top.forEach(item => {
        console.log(
            `${item.provider:<15} ` +
            `${item.instance_type:<25} ` +
            `${item.gpu_count:<8} ` +
            `$${item.price_per_hour.toFixed(2):<14} ` +
            `$${item.price_per_gpu.toFixed(2):<14}`
        );
    });
    
    console.log('='.repeat(80));
}

async function main() {
    console.log('='.repeat(80));
    console.log('Cloud GPU Price Comparison Tool');
    console.log('='.repeat(80));
    console.log();
    
    // Compare A100 prices
    console.log('📊 Comparing A100 GPU prices...');
    const a100Prices = await getAllProviderPrices('A100');
    printComparisonTable(a100Prices, 10);
    
    // Find cheapest single GPU instance
    console.log('\n🔍 Finding cheapest single A100 instance...');
    const cheapest = findCheapestInstance(a100Prices, 1);
    if (cheapest) {
        console.log(`✅ Cheapest: ${cheapest.provider} - ${cheapest.instance_type}`);
        console.log(`   Price: $${cheapest.price_per_hour}/hour ($${cheapest.price_per_gpu.toFixed(2)} per GPU)`);
    }
    
    console.log('\n' + '='.repeat(80));
    console.log('✅ Comparison complete!');
    console.log('='.repeat(80));
}

if (require.main === module) {
    main().catch(console.error);
}

module.exports = {
    getAllProviderPrices,
    comparePrices,
    findCheapestInstance
};

