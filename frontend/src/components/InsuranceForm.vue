<template>
  <div class="insurance-form">
    <h2>여행자 보호 보험 신청</h2>
    <form @submit.prevent="submitForm">
      <div class="form-group">
        <label for="name">이름</label>
        <input id="name" v-model="form.name" required />
      </div>
      <div class="form-group">
        <label for="email">이메일</label>
        <input id="email" type="email" v-model="form.email" required />
      </div>
      <div class="form-group">
        <label for="destination">여행지</label>
        <input id="destination" v-model="form.destination" required />
      </div>
      <div class="form-group">
        <label for="startDate">여행 시작일</label>
        <input id="startDate" type="date" v-model="form.startDate" required />
      </div>
      <div class="form-group">
        <label for="endDate">여행 종료일</label>
        <input id="endDate" type="date" v-model="form.endDate" required />
      </div>
      <button type="submit">신청하기</button>
    </form>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import axios from 'axios'

const form = reactive({
  name: '',
  email: '',
  destination: '',
  startDate: '',
  endDate: ''
})

const submitForm = async () => {
  try {
    const response = await axios.post('/api/insurance/apply', form)
    alert('신청이 완료되었습니다!')
  } catch (error) {
    console.error(error)
    alert('신청 중 오류가 발생했습니다.')
  }
}
</script>

<style scoped>
.insurance-form {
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
input {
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