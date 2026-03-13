<template>
    <div class="user-layout">
      <!-- 顶部标题栏 -->
      <div class="header p-p-3 p-shadow-3">
        <div class="header-content">
          <i class="pi pi-ticket mr-2"></i>
          <span>剧院票务系统 | 用户模式 | 《数据库引论》课程设计</span>
        </div>
        
        <div class="user-actions">
          <Button icon="pi pi-bell" class="p-button-rounded p-button-text p-button-lg" v-badge="3" />
          
          <div class="user-card" @click="toggleUserMenu">
            <Avatar label="张" shape="circle" class="mr-2" />
            <span>张用户</span>
            <i class="pi pi-chevron-down ml-2"></i>
          </div>
        </div>
      </div>
  
      <div class="main-container">
        <!-- 侧边栏导航 -->
        <div class="sidebar p-shadow-5">
          <div class="user-info-card p-p-3">
            <Avatar label="张" size="xlarge" shape="circle" class="mb-3" />
            <div class="user-name">张用户</div>
            <div class="user-email">user@theater.com</div>
          </div>
          
          <div class="nav-menu">
            <div class="nav-item" :class="{active: activeTab === 'usershop'}" @click="setActiveTab('usershop')">
              <i class="pi pi-shopping-cart mr-3"></i>
              <span class="nav-label">演出购票</span>
              <Badge value="12" severity="info" />
            </div>
            
            <div class="p-mt-3">
              <h5 class="p-text-uppercase p-text-bold p-pl-3" style="color: #6c757d; letter-spacing: 1px;">
                <i class="pi pi-ticket mr-2"></i>电子票夹
              </h5>
              
              <div class="nav-item" :class="{active: activeTab === 'userfinished'}" @click="setActiveTab('userfinished')">
                <i class="pi pi-check-circle mr-3"></i>
                <span class="nav-label">已完成订单</span>
                <Badge value="5" severity="success" />
              </div>
              
              <div class="nav-item" :class="{active: activeTab === 'usersending'}" @click="setActiveTab('usersending')">
                <i class="pi pi-ticket mr-3"></i>
                <span class="nav-label">已出票订单</span>
                <Badge value="3" />
              </div>
              
              <div class="nav-item" :class="{active: activeTab === 'userunsend'}" @click="setActiveTab('userunsend')">
                <i class="pi pi-clock mr-3"></i>
                <span class="nav-label">未付款订单</span>
                <Badge value="4" severity="warning" />
              </div>
            </div>
            
            <div class="p-mt-4">
              <h5 class="p-text-uppercase p-text-bold p-pl-3" style="color: #6c757d; letter-spacing: 1px;">
                <i class="pi pi-user mr-2"></i>我的账户
              </h5>
              
              <div class="nav-item" :class="{active: activeTab === 'indimsg'}" @click="setActiveTab('indimsg')">
                <i class="pi pi-id-card mr-3"></i>
                <span class="nav-label">个人信息</span>
              </div>
              
              <div class="nav-item" :class="{active: activeTab === 'changepwd'}" @click="setActiveTab('changepwd')">
                <i class="pi pi-lock mr-3"></i>
                <span class="nav-label">修改密码</span>
              </div>
            </div>
          </div>
        </div>
  
        <!-- 主内容区 -->
        <div class="main-content">
          <div class="content-header p-mb-4">
            <div>
              <h1 class="page-title">
                <i class="pi mr-3" :class="pageTitleIcon" style="color: var(--primary-color);"></i>
                {{ pageTitle }}
              </h1>
              <Breadcrumb :home="home" :model="breadcrumbItems" class="p-mt-2" />
            </div>
            
            <div class="content-actions">
              <Button icon="pi pi-refresh" label="刷新" class="p-button-outlined p-button-secondary p-button-sm" @click="refreshPage" />
              <Button icon="pi pi-question-circle" label="帮助" class="p-button-help p-button-sm" />
            </div>
          </div>
  
          <!-- 动态内容区域 -->
          <div class="content-card p-p-4 p-mb-5">
            <transition name="fade" mode="out-in">
              <!-- 演出购票 -->
              <div v-if="activeTab === 'usershop'">
                <usershop />
              </div>
              
              <!-- 已完成订单 -->
              <div v-if="activeTab === 'userfinished'">
                <userfinished />
              </div>
              
              <!-- 已出票订单 -->
              <div v-if="activeTab === 'usersending'">
                <usersending />
              </div>
              
              <!-- 未付款订单 -->
              <div v-if="activeTab === 'userunsend'">
                <userunsend />
              </div>
              
              <!-- 个人信息 -->
              <div v-if="activeTab === 'indimsg'">
                <indimsg />
              </div>
              
              <!-- 修改密码 -->
              <div v-if="activeTab === 'changepwd'">
                <changepwd />
              </div>
            </transition>
          </div>
          
          <!-- 推荐演出 -->
          <div v-if="activeTab === 'usershop'" class="content-card p-p-4">
            <div class="p-d-flex p-ai-center p-jc-between p-mb-4">
              <h3 class="p-text-bold">
                <i class="pi pi-star-fill mr-2" style="color: #FFD700;"></i> 
                热门推荐
              </h3>
              <Button label="查看全部" icon="pi pi-arrow-right" class="p-button-text p-button-sm" />
            </div>
            
            <div class="p-grid">
              <div class="p-col-12 p-md-4" v-for="i in 3" :key="'rec'+i">
                <Card class="performance-card">
                  <template #header>
                    <div class="card-image p-text-center p-p-4">
                      <h3 class="p-text-light">演出海报 {{i}}</h3>
                    </div>
                  </template>
                  <template #title>经典话剧《雷雨》第{{i}}季</template>
                  <template #subtitle>
                    <div class="p-d-flex p-ai-center p-mt-2">
                      <i class="pi pi-calendar mr-2"></i>
                      <span>2023年9月{{10+i}}日 19:30</span>
                    </div>
                    <div class="p-d-flex p-ai-center p-mt-2">
                      <i class="pi pi-map-marker mr-2"></i>
                      <span>国家大剧院 · 戏剧场</span>
                    </div>
                  </template>
                  <template #footer>
                    <div class="p-d-flex p-ai-center p-jc-between">
                      <span class="price p-text-bold">¥{{180 + i*100}}</span>
                      <Button label="选座购票" icon="pi pi-ticket" class="p-button-primary p-button-sm" />
                    </div>
                  </template>
                </Card>
              </div>
            </div>
          </div>
        </div>
      </div>
      
      <!-- 底部版权信息 -->
      <div class="p-p-3 p-text-center p-text-sm" style="background-color: #f8f9fa; color: #6c757d;">
        © 2023 剧院票务系统 - 《数据库引论》课程设计 | 版权所有
      </div>
    </div>
  </template>
  
  <script>
  import { ref, computed } from 'vue';
  import Button from 'primevue/button';
  import Avatar from 'primevue/avatar';
  import Badge from 'primevue/badge';
  import Breadcrumb from 'primevue/breadcrumb';
  import Card from 'primevue/card';
  
  import usershop from '@/components/UserShop.vue';
  import userfinished from '@/components/UserOrder/UserUsed.vue';
  import usersending from '@/components/UserOrder/UserUnused.vue';
  import userunsend from '@/components/UserOrder/UserUnpaid.vue';
  import indimsg from '@/components/UserMsg/IndiMsg.vue';
  import changepwd from '@/components/UserMsg/ChPwd.vue';
  
  export default {
    name: 'UserLayout',
    components: {
      Button,
      Avatar,
      Badge,
      Breadcrumb,
      Card,
      usershop,
      userfinished,
      usersending,
      userunsend,
      indimsg,
      changepwd
    },
    setup() {
      const activeTab = ref('usershop');
      
      // 页面标题和图标
      const pageTitle = computed(() => {
        switch(activeTab.value) {
          case 'usershop': return '演出购票';
          case 'userfinished': return '已完成订单';
          case 'usersending': return '已出票订单';
          case 'userunsend': return '未付款订单';
          case 'indimsg': return '个人信息';
          case 'changepwd': return '修改密码';
          default: return '用户中心';
        }
      });
      
      const pageTitleIcon = computed(() => {
        switch(activeTab.value) {
          case 'usershop': return 'pi-shopping-cart';
          case 'userfinished': return 'pi-check-circle';
          case 'usersending': return 'pi-ticket';
          case 'userunsend': return 'pi-clock';
          case 'indimsg': return 'pi-user';
          case 'changepwd': return 'pi-lock';
          default: return 'pi-home';
        }
      });
      
      // 面包屑导航
      const home = ref({
        icon: 'pi pi-home',
        to: '/user'
      });
      
      const breadcrumbItems = ref([
        { label: '用户中心' },
        { label: pageTitle }
      ]);
      
      // 设置活动标签页
      const setActiveTab = (tab) => {
        activeTab.value = tab;
      };
      
      // 刷新页面
      const refreshPage = () => {
        window.location.reload();
      };
      
      // 切换用户菜单
      const toggleUserMenu = () => {
        // 实际项目中这里会显示用户菜单
        console.log("显示用户菜单");
      };
      
      return {
        activeTab,
        pageTitle,
        pageTitleIcon,
        home,
        breadcrumbItems,
        setActiveTab,
        refreshPage,
        toggleUserMenu
      };
    }
  }
  </script>
  
  <style scoped>
  .user-layout {
    display: flex;
    flex-direction: column;
    min-height: 100vh;
    background-color: #f8f9fa;
  }
  
  .header {
    background: linear-gradient(120deg, #4361ee, #3a0ca3);
    color: white;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.8rem 2rem;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  }
  
  .header-content {
    display: flex;
    align-items: center;
    font-size: 1.2rem;
    font-weight: 600;
  }
  
  .user-actions {
    display: flex;
    align-items: center;
    gap: 1.5rem;
  }
  
  .user-card {
    display: flex;
    align-items: center;
    cursor: pointer;
    padding: 0.5rem;
    border-radius: 8px;
    transition: background-color 0.3s;
  }
  
  .user-card:hover {
    background-color: rgba(255, 255, 255, 0.1);
  }
  
  .main-container {
    display: flex;
    flex: 1;
    overflow: hidden;
  }
  
  .sidebar {
    width: 280px;
    background: white;
    padding: 1.5rem 1rem;
    border-right: 1px solid #e9ecef;
    overflow-y: auto;
  }
  
  .user-info-card {
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 1.5rem 1rem;
    border-bottom: 1px solid #e9ecef;
    margin-bottom: 1rem;
  }
  
  .user-name {
    font-size: 1.2rem;
    font-weight: 600;
    margin-bottom: 0.25rem;
  }
  
  .user-email {
    color: #6c757d;
    font-size: 0.9rem;
  }
  
  .nav-menu {
    padding: 0 0.5rem;
  }
  
  .nav-item {
    display: flex;
    align-items: center;
    padding: 0.8rem 1rem;
    border-radius: 8px;
    margin-bottom: 0.25rem;
    cursor: pointer;
    transition: all 0.3s;
    color: #495057;
  }
  
  .nav-item:hover {
    background-color: #f8f9fa;
  }
  
  .nav-item.active {
    background-color: #e6f7ff;
    color: #4361ee;
    font-weight: 600;
  }
  
  .nav-item i {
    font-size: 1.1rem;
  }
  
  .nav-label {
    flex: 1;
  }
  
  .main-content {
    flex: 1;
    overflow: auto;
    padding: 2rem;
  }
  
  .content-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 1.5rem;
  }
  
  .page-title {
    font-size: 1.8rem;
    font-weight: 600;
    color: #343a40;
    display: flex;
    align-items: center;
  }
  
  .content-actions {
    display: flex;
    gap: 0.8rem;
  }
  
  .content-card {
    background: white;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
    margin-bottom: 1.5rem;
  }
  
  .performance-card {
    border: 1px solid #e9ecef;
    border-radius: 10px;
    overflow: hidden;
    transition: transform 0.3s, box-shadow 0.3s;
    height: 100%;
  }
  
  .performance-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 16px rgba(0, 0, 0, 0.1);
  }
  
  .card-image {
    height: 160px;
    background: linear-gradient(45deg, #4895ef, #4361ee);
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 1.2rem;
    font-weight: bold;
  }
  
  .price {
    font-weight: 600;
    color: #4361ee;
    font-size: 1.2rem;
  }
  
  /* 动画效果 */
  .fade-enter-active,
  .fade-leave-active {
    transition: opacity 0.3s;
  }
  
  .fade-enter-from,
  .fade-leave-to {
    opacity: 0;
  }
  
  /* 响应式设计 */
  @media (max-width: 992px) {
    .sidebar {
      width: 240px;
    }
    
    .content-header {
      flex-direction: column;
      gap: 1rem;
    }
    
    .content-actions {
      width: 100%;
      justify-content: flex-end;
    }
  }
  
  @media (max-width: 768px) {
    .main-container {
      flex-direction: column;
    }
    
    .sidebar {
      width: 100%;
      height: auto;
      max-height: 300px;
      overflow-y: auto;
    }
    
    .header-content span {
      font-size: 1rem;
    }
  }
  </style>