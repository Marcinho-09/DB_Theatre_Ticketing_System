// import Vue from 'vue'
// import VueRouter from 'vue-router'
// import LogRes from '@/components/MyLogReg'
// import user from '@/components/MyUser'
// import manage from '@/components/MyManage'
// Vue.use(VueRouter)
// export default new VueRouter({
//     mode:'history',
//     routes: [
//         {
//             path:'/',
//             redirect:'/login'
//         },
//         {
//             path: '/login',
//             component: LogRes,
//             meta: {
//                 title: "登录"
//             },
//         },
//         {
//             path: '/user',
//             component: user,
//             meta: {
//                 title: "用户界面"
//             }
//         },
//         {
//             path: '/manage',
//             component: manage,
//             meta: {
//                 title: "后台管理界面"
//             }
//         },
//     ]
// })

// src/router/index.js
import { createRouter, createWebHistory } from 'vue-router';
import LoginView from '@/views/LoginView.vue';
import UserView from '@/views/UserView.vue';
import ManageView from '@/views/ManageView.vue';

// 创建路由实例
const router = createRouter({
  history: createWebHistory(process.env.BASE_URL),
  routes: [
    {
      path: '/',
      redirect: '/login',
      meta: { title: '首页' }
    },
    {
      path: '/login',
      name: 'Login',
      component: LoginView,
      meta: {
        title: "登录",
        transition: 'slide-right'
      }
    },
    {
      path: '/user',
      name: 'User',
      component: UserView,
      meta: {
        title: "用户界面",
        requiresAuth: true,
        transition: 'slide-left'
      }
    },
    {
      path: '/manage',
      name: 'Manage',
      component: ManageView,
      meta: {
        title: "后台管理界面",
        requiresAuth: true,
        requiresAdmin: true,
        transition: 'fade'
      }
    },
    {
      path: '/:pathMatch(.*)*',
      redirect: '/login',
      meta: { title: '页面不存在' }
    }
  ],
  scrollBehavior(to, from, savedPosition) {
    // 平滑滚动到顶部
    return new Promise((resolve) => {
      setTimeout(() => {
        resolve({ top: 0, behavior: 'smooth' })
      }, 300)
    })
  }
});

// 全局路由守卫
router.beforeEach((to, from, next) => {
  // 更新页面标题
  document.title = to.meta.title ? `${to.meta.title} | 剧院票务系统` : '剧院票务系统';
  
  // 检查是否需要认证
  if (to.matched.some(record => record.meta.requiresAuth)) {
    const token = localStorage.getItem('token');
    if (!token) {
      next({
        path: '/login',
        query: { redirect: to.fullPath }
      });
      return;
    }
    
    // 检查管理员权限
    if (to.matched.some(record => record.meta.requiresAdmin)) {
      const userRole = localStorage.getItem('role');
      if (userRole !== 'admin') {
        next({ path: '/user' });
        return;
      }
    }
  }
  
  next();
});

// 添加路由过渡效果
router.afterEach((to, from) => {
  const toDepth = to.path.split('/').length;
  const fromDepth = from.path.split('/').length;
  to.meta.transition = toDepth < fromDepth ? 'slide-right' : 'slide-left';
});

export default router;