import Vue from 'vue'
import App from './App.vue'
import {createApp} from 'vue';
import PrimeVue from 'primevue/config';
import ToastService from 'primevue/ToastService';

import 'primevue/resources/themes/saga-blue/theme.css'
import 'primevue/resources/primevue.min.css'
import 'primeicons/primeicons.css'

import 'element-ui/lib/theme-chalk/index.css';
import router from '@/router'

//引入axios配置
import axios from '@/api/index'

// 引入组件
import Button from 'primevue/button'
import InputText from 'primevue/inputtext'
import Password from 'primevue/password'
import Toast from 'primevue/toast'

const app = createApp(App)

app.use(PrimeVue)
app.use(ToastService)

// 注册全局组件
app.component('Button', Button)
app.component('InputText', InputText)
app.component('Password', Password)
app.component('Toast', Toast)

app.mount('#app')
// Vue.use(ElementUI);
// Vue.config.productionTip = false
// //修改vue的原型链
// Vue.prototype.$axios = axios

// new Vue({
//   axios,
//   router,
//   render: h => h(App),
// }).$mount('#app')
