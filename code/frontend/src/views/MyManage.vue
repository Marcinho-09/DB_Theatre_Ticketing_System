<template>
    <div class="admin-layout">
      <!-- 顶部标题栏 -->
      <div class="header p-p-3 p-shadow-3">
        <div class="header-content">
          <i class="pi pi-ticket mr-2"></i>
          <span>剧院票务系统 | 管理模式 | 《数据库引论》课程设计</span>
        </div>
        <div class="user-info">
          <Avatar icon="pi pi-user" shape="circle" class="mr-2" />
          <span>管理员</span>
        </div>
      </div>
  
      <div class="body-container">
        <!-- 侧边导航栏 -->
        <div class="sidebar p-shadow-5">
          <Panel header="系统菜单" toggleable>
            <Menu :model="menuItems" class="p-mt-3" />
          </Panel>
          
          <div class="quick-actions p-mt-5">
            <h4>快捷操作</h4>
            <div class="action-buttons">
              <Button icon="pi pi-plus" label="新增剧目" class="p-button-sm p-button-text" />
              <Button icon="pi pi-user-plus" label="添加账号" class="p-button-sm p-button-text" />
              <Button icon="pi pi-chart-bar" label="查看报表" class="p-button-sm p-button-text" />
            </div>
          </div>
        </div>
  
        <!-- 主内容区 -->
        <div class="main-content">
          <div class="content-header">
            <Breadcrumb :home="home" :model="breadcrumbItems" />
            <div class="content-actions">
              <Button icon="pi pi-refresh" class="p-button-rounded p-button-text" @click="refreshPage" />
              <Button icon="pi pi-cog" class="p-button-rounded p-button-text" />
            </div>
          </div>
  
          <div class="content-body">
            <TabView v-model:activeIndex="activeTab">
              <!-- 剧目管理 -->
              <TabPanel header="剧目管理">
                <manageshop />
              </TabPanel>
              
              <!-- 剧场管理 -->
              <TabPanel header="剧场管理">
                <managevenue />
              </TabPanel>
              
              <!-- 账号管理 -->
              <TabPanel header="账号管理">
                <manageaccount />
              </TabPanel>
              
              <!-- 订单管理 -->
              <TabPanel header="订单管理">
                <TabView class="nested-tabs">
                  <TabPanel header="全部订单">
                    <orderall />
                  </TabPanel>
                  <TabPanel header="未付款订单">
                    <orderunpaid />
                  </TabPanel>
                  <TabPanel header="未发货订单">
                    <orderunsend />
                  </TabPanel>
                </TabView>
              </TabPanel>
            </TabView>
          </div>
        </div>
      </div>
    </div>
  </template>
  
  <script>
  import { ref } from 'vue';
  import Menu from 'primevue/menu';
  import TabView from 'primevue/tabview';
  import TabPanel from 'primevue/tabpanel';
  import Panel from 'primevue/panel';
  import Avatar from 'primevue/avatar';
  import Button from 'primevue/button';
  import Breadcrumb from 'primevue/breadcrumb';
  
  import manageshop from '@/components/ManageShop.vue';
  import managevenue from '@/components/ManageVenue.vue';
  import manageaccount from '@/components/ManageAccount.vue';
  import orderall from '@/components/ManageOrder/AllOrders.vue';
  import orderunpaid from '@/components/ManageOrder/Unpaid.vue';
  import orderunsend from '@/components/ManageOrder/UnSend.vue';
  
  export default {
    components: {
      Menu,
      TabView,
      TabPanel,
      Panel,
      Avatar,
      Button,
      Breadcrumb,
      manageshop,
      managevenue,
      manageaccount,
      orderall,
      orderunpaid,
      orderunsend
    },
    setup() {
      const activeTab = ref(0);
      
      // 菜单项数据
      const menuItems = ref([
        {
          label: '剧目管理',
          icon: 'pi pi-images',
          command: () => { activeTab.value = 0; }
        },
        {
          label: '剧场管理',
          icon: 'pi pi-home',
          command: () => { activeTab.value = 1; }
        },
        {
          label: '账号管理',
          icon: 'pi pi-users',
          command: () => { activeTab.value = 2; }
        },
        {
          label: '订单管理',
          icon: 'pi pi-shopping-cart',
          items: [
            {
              label: '全部订单',
              icon: 'pi pi-list',
              command: () => { activeTab.value = 3; }
            },
            {
              label: '未付款订单',
              icon: 'pi pi-money-bill',
              command: () => { activeTab.value = 3; }
            },
            {
              label: '未发货订单',
              icon: 'pi pi-truck',
              command: () => { activeTab.value = 3; }
            }
          ]
        }
      ]);
      
      // 面包屑导航
      const home = ref({
        icon: 'pi pi-home',
        to: '/manage'
      });
      
      const breadcrumbItems = ref([
        { label: '剧院管理' },
        { label: '控制面板' }
      ]);
      
      // 刷新当前页面
      const refreshPage = () => {
        window.location.reload();
      };
      
      return {
        activeTab,
        menuItems,
        home,
        breadcrumbItems,
        refreshPage
      };
    }
  }
  </script>
  
  <style scoped>
  .admin-layout {
    display: flex;
    flex-direction: column;
    height: 100vh;
    background-color: #f8f9fa;
  }
  
  .header {
    background: linear-gradient(120deg, #2c3e50, #4a6491);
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
  
  .header-content i {
    font-size: 1.5rem;
  }
  
  .user-info {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    font-size: 1rem;
  }
  
  .body-container {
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
    display: flex;
    flex-direction: column;
  }
  
  .quick-actions {
    padding: 1rem;
    background: #f8f9fa;
    border-radius: 8px;
  }
  
  .quick-actions h4 {
    margin-bottom: 1rem;
    color: #495057;
    font-weight: 600;
  }
  
  .action-buttons {
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
  }
  
  .main-content {
    flex: 1;
    display: flex;
    flex-direction: column;
    overflow: hidden;
    padding: 1.5rem;
  }
  
  .content-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1.5rem;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid #e9ecef;
  }
  
  .content-actions {
    display: flex;
    gap: 0.5rem;
  }
  
  .content-body {
    flex: 1;
    overflow: auto;
    background: white;
    border-radius: 8px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
    padding: 1.5rem;
  }
  
  .nested-tabs {
    margin-top: 1rem;
  }
  
  /* 响应式设计 */
  @media (max-width: 992px) {
    .sidebar {
      width: 220px;
    }
  }
  
  @media (max-width: 768px) {
    .body-container {
      flex-direction: column;
    }
    
    .sidebar {
      width: 100%;
      height: auto;
      border-right: none;
      border-bottom: 1px solid #e9ecef;
    }
    
    .header-content span {
      font-size: 1rem;
    }
  }
  
  /* 动画效果 */
  .p-tabview-panel {
    animation: fadeIn 0.3s ease-in-out;
  }
  
  @keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
  }
  </style>