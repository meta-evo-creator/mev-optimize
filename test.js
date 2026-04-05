/**
 * Test file for mev-optimize skill
 * 
 * This file contains tests to verify the functionality of mev-optimize skill.
 */

const mevoptimize = require('./index.js');

async function runTests() {
  console.log('馃И Starting mev-optimize skill tests...\n');
  
  let passed = 0;
  let failed = 0;
  
  // Test 1: Skill initialization
  console.log('Test 1: Skill Initialization');
  try {
    const initResult = await mevoptimize.initialize();
    if (initResult.success && initResult.capabilities.length > 0) {
      console.log('鉁?Initialization test passed');
      passed++;
    } else {
      console.log('鉂?Initialization test failed');
      failed++;
    }
  } catch (error) {
    console.log('鉂?Initialization test failed with error:', error.message);
    failed++;
  }
  
  // Test 2: Skill processing
  console.log('\nTest 2: Skill Processing');
  try {
    const processResult = await mevoptimize.process('test input');
    if (processResult.result && processResult.metadata) {
      console.log('鉁?Processing test passed');
      console.log('   Score: ' + processResult.result.score);
      passed++;
    } else {
      console.log('鉂?Processing test failed');
      failed++;
    }
  } catch (error) {
    console.log('鉂?Processing test failed with error:', error.message);
    failed++;
  }
  
  // Test 3: Skill information
  console.log('\nTest 3: Skill Information');
  try {
    const info = mevoptimize.getInfo();
    if (info.name === 'mev-optimize' && info.mev4Position) {
      console.log('鉁?Skill information test passed');
      console.log('   MEV4 Position: ' + info.mev4Position);
      passed++;
    } else {
      console.log('鉂?Skill information test failed');
      failed++;
    }
  } catch (error) {
    console.log('鉂?Skill information test failed with error:', error.message);
    failed++;
  }
  
  // Summary
  console.log('\n' + '='.repeat(50));
  console.log('馃搳 TEST SUMMARY');
  console.log('='.repeat(50));
  console.log('Total tests: ' + (passed + failed));
  console.log('鉁?Passed: ' + passed);
  console.log('鉂?Failed: ' + failed);
  console.log('馃搱 Success rate: ' + Math.round((passed / (passed + failed)) * 100) + '%');
  
  if (failed === 0) {
    console.log('\n馃帀 All tests passed! mev-optimize skill is ready for use.');
    return true;
  } else {
    console.log('\n鈿狅笍 Some tests failed. Please check the implementation.');
    return false;
  }
}

// Run tests if this file is executed directly
if (require.main === module) {
  runTests().then(success => {
    process.exit(success ? 0 : 1);
  }).catch(error => {
    console.error('Test runner error:', error);
    process.exit(1);
  });
}

module.exports = { runTests };
