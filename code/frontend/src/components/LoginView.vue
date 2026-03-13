<template>
    <div class="container">
      <div class="card">
        <div class="head">
          剧院票务系统
        </div>
        
        <div class="transition-container">
          <!-- 登录视图 -->
          <div class="view" :class="{active: target === 1}">
            <div class="p-fluid">
              <div class="p-field">
                <label for="loginMobile" class="sr-only">手机号</label>
                <InputText 
                  id="loginMobile" 
                  v-model="login_form.userortel" 
                  placeholder="手机号" 
                />
              </div>
              
              <div class="p-field">
                <label for="loginPassword" class="sr-only">密码</label>
                <Password 
                  id="loginPassword" 
                  v-model="login_form.password" 
                  placeholder="密码" 
                  :feedback="false" 
                  toggleMask 
                />
              </div>
              
              <div class="p-field btns">
                <Button label="登录" @click="llogin" />
              </div>
            </div>
            
            <div class="operate">
              <span @click="change(2)">注册账号</span>
              <span @click="change(3)">忘记密码</span>
            </div>
          </div>
          
          <!-- 注册视图 -->
          <div class="view" :class="{active: target === 2}">
            <div class="p-fluid">
              <div class="p-field">
                <label for="regUsername" class="sr-only">用户名</label>
                <InputText 
                  id="regUsername" 
                  v-model="reg_form.username" 
                  placeholder="用户名" 
                />
              </div>
              
              <div class="p-field">
                <label for="regPassword" class="sr-only">密码</label>
                <Password 
                  id="regPassword" 
                  v-model="reg_form.password" 
                  placeholder="密码(包含大小写字母、数字，长度在6-12之间)" 
                  :feedback="true" 
                  toggleMask 
                />
              </div>
              
              <div class="p-field">
                <label for="regMobile" class="sr-only">手机号码</label>
                <InputText 
                  id="regMobile" 
                  v-model="reg_form.telephone" 
                  placeholder="手机号码" 
                />
              </div>
              
              <div class="p-field btns">
                <Button label="注册" @click="zhuce" />
              </div>
            </div>
            
            <div class="footer">
              <span @click="change(1)">返回登录</span>
            </div>
          </div>
          
          <!-- 找回密码视图 -->
          <div class="view" :class="{active: target === 3}">
            <div class="p-fluid">
              <div class="p-field">
                <label for="findMobile" class="sr-only">手机号码</label>
                <InputText 
                  id="findMobile" 
                  v-model="findback_form.telephone" 
                  placeholder="手机号码" 
                />
              </div>
              
              <div class="p-field">
                <label for="findPassword" class="sr-only">新密码</label>
                <Password 
                  id="findPassword" 
                  v-model="findback_form.password" 
                  placeholder="新密码" 
                  :feedback="true" 
                  toggleMask 
                />
              </div>
              
              <div class="p-field" style="display: flex; gap: 10px;">
                <InputText 
                  v-model="findback_form.vercode" 
                  placeholder="验证码" 
                  style="flex: 1" 
                />
                <Button 
                  :label="getcode_show ? '获取验证码' : `${time_count}s后重新获取`" 
                  @click="send_vercode_pre" 
                  :disabled="!getcode_show" 
                />
              </div>
              
              <div class="p-field btns">
                <Button label="确认修改" @click="findback" />
              </div>
            </div>
            
            <div class="footer">
              <span @click="change(1)">返回登录</span>
            </div>
          </div>
        </div>
      </div>
      
      <Toast />
    </div>
  </template>
  
  <script>
  import { ref } from 'vue';
  import Button from 'primevue/button';
  import InputText from 'primevue/inputtext';
  import Password from 'primevue/password';
  import Toast from 'primevue/toast';
  
  export default {
    name: 'LoginPage',
    components: {
      Button,
      InputText,
      Password,
      Toast
    },
    setup() {
      const toast = ref(null);
      
      const showToast = (severity, summary, detail) => {
        if (toast.value) {
          toast.value.add({
            severity,
            summary,
            detail,
            life: 3000
          });
        }
      };
      
      return {
        toast,
        showToast
      };
    },
    data() {
      return {
        getcode_show: true,
        time_count: 0,
        timer: null,
        target: 1,
        login_form: {
          userortel: '',
          password: '',
        },
        reg_form: {
          username: '',
          password: '',
          telephone: '',
          vercode: ''
        },
        findback_form: {
          telephone: '',
          password: '',
          vercode: ''
        }
      };
    },
    methods: {
      change(id) {
        this.target = id;
      },
      findback() {
        this.showToast('success', '操作成功', '密码修改功能已触发');
      },
      zhuce() {
        this.showToast('success', '注册成功', '您的账户已成功注册');
        this.target = 1;
      },
      llogin() {
        this.showToast('success', '登录成功', '欢迎使用剧院票务系统');
        // 模拟路由跳转
        setTimeout(() => {
          // 实际项目中应使用Vue Router
          console.log('跳转到仪表盘');
        }, 1500);
      },
      send_vercode_pre() {
        this.getcode_show = false;
        this.time_count = 60;
        this.timer = setInterval(() => {
          if (this.time_count > 0) {
            this.time_count--;
          } else {
            this.getcode_show = true;
            clearInterval(this.timer);
            this.timer = null;
          }
        }, 1000);
        
        this.showToast('info', '验证码已发送', '请注意查收手机短信');
      }
    },
    beforeUnmount() {
      if (this.timer) {
        clearInterval(this.timer);
      }
    }
  }
  </script>
  
  <style scoped>
  * {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
  }
  
  .container {
    width: 100%;
    max-width: 450px;
    perspective: 1000px;
    margin: 0 auto;
  }
  
  .card {
    background: white;
    border-radius: 12px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.25);
    padding: 30px;
    transition: transform 0.6s, opacity 0.4s;
    transform-style: preserve-3d;
  }
  
  .head {
    text-align: center;
    height: 50px;
    line-height: 50px;
    font-size: 24px;
    font-weight: 600;
    color: #2563eb;
    margin-bottom: 25px;
    border-bottom: 2px solid #f3f4f6;
  }
  
  .p-inputtext, .p-button {
    width: 100%;
    height: 45px;
    font-size: 16px;
  }
  
  .p-field {
    margin-bottom: 1.5rem;
  }
  
  .btns {
    margin-top: 1.5rem;
  }
  
  .p-button {
    background: #2563eb;
    border: none;
    transition: all 0.3s;
  }
  
  .p-button:hover {
    background: #1d4ed8;
    transform: translateY(-2px);
    box-shadow: 0 4px 8px rgba(37, 99, 235, 0.3);
  }
  
  .operate {
    display: flex;
    justify-content: space-between;
    margin-top: 20px;
    color: #4b5563;
    font-size: 15px;
  }
  
  .operate span {
    cursor: pointer;
    transition: color 0.3s;
    padding: 5px 10px;
    border-radius: 4px;
  }
  
  .operate span:hover {
    color: #2563eb;
    background: #eff6ff;
  }
  
  .divider {
    display: flex;
    align-items: center;
    margin: 20px 0;
    color: #9ca3af;
  }
  
  .divider::before, .divider::after {
    content: '';
    flex: 1;
    height: 1px;
    background: #e5e7eb;
  }
  
  .divider span {
    padding: 0 15px;
  }
  
  .transition-container {
    position: relative;
    min-height: 350px;
  }
  
  .view {
    position: absolute;
    width: 100%;
    opacity: 0;
    transform: rotateY(90deg);
    transition: all 0.5s ease;
  }
  
  .view.active {
    opacity: 1;
    transform: rotateY(0deg);
  }
  
  .footer {
    text-align: center;
    margin-top: 20px;
    color: #6b7280;
    font-size: 14px;
  }
  
  .footer span {
    cursor: pointer;
    color: #2563eb;
    font-weight: 500;
  }
  </style>
  
  <style>
  /* 全局样式 - 实际项目中应放在App.vue或main.js中 */
  body {
    font-family: 'Inter', 'PingFang SC', 'Microsoft YaHei', sans-serif;
    background: linear-gradient(135deg, #2b4b6b 0%, #1a365d 100%);
    height: 100vh;
    display: flex;
    justify-content: center;
    align-items: center;
    margin: 0;
    padding: 20px;
  }
  
  .sr-only {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    border: 0;
  }
  </style>