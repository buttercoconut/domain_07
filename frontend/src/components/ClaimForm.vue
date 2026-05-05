<template>
  <div class="claim-form">
    <h2>보험금 청구</h2>
    <form @submit.prevent="submitClaim">
      <div class="form-group">
        <label for="policyNumber">보험증서 번호</label>
        <input id="policyNumber" v-model="claim.policyNumber" required />
      </div>
      <div class="form-group">
        <label for="incidentDate">사고 일시</label>
        <input id="incidentDate" type="date" v-model="claim.incidentDate" required />
      </div>
      <div class="form-group">
        <label for="description">사고 내용</label>
        <textarea id="description" v-model="claim.description" required />
      </div>
      <button type="submit">청구하기</button>
    </form>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import axios from 'axios'

const claim = reactive({
  policyNumber: '',
  incidentDate: '',
  description: ''
})

const submitClaim = async () => {
  try {
    const response = await axios.post('/api/insurance/claim', claim)
    alert('청구가 접수되었습니다!')
  } catch (error) {
    console.error(error)
    alert('청구 중 오류가 발생했습니다.')
  }
}
</script>

<style scoped>
.claim-form {
  max-width: 400px;
  margin: 0 auto;
  padding: 1rem;
  border: 1px solid #ccc;
  border-radius: 8px;
}
.form-group {
  margin-bottom: 1rem;
}
label {
  display: block;
  margin-bottom: 0.5rem;
}
input, textarea {
  width: 100%;
  padding: 0.5rem;
  box-sizing: border-box;
}
button {
  padding: 0.75rem 1.5rem;
  background-color: #42b983;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}
button:hover {
  background-color: #369870;
}
</style>