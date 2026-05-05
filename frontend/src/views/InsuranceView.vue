<template>
  <div class="insurance-view">
    <InsuranceForm />
    <hr />
    <ClaimForm />
  </div>
</template>

<script setup>
import InsuranceForm from '../components/InsuranceForm.vue'
import ClaimForm from '../components/ClaimForm.vue'
</script>

<style scoped>
.insurance-view {
  padding: 2rem;
}
hr {
  margin: 2rem 0;
}
</style>