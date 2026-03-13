<template>
    <div>
        <div class="header">
            &nbsp;&nbsp; 剧院票务系统 | 管理模式 | 《数据库引论》课程设计
        </div>
        <div class="body">
            <div class="liner">
                <el-menu default-active="1" class="el-menu-vertical-demo" background-color="#545c64" text-color="#fff"
                    active-text-color="#ffd04b" @select="handleselect">

                    <el-menu-item index="1">
                        <i class="el-icon-menu"></i>
                        <span slot="title">剧目管理</span>
                    </el-menu-item>

                    <el-menu-item index="2">
                        <i class="el-icon-s-home"></i>
                        <span slot="title">剧场管理</span>
                    </el-menu-item>

                    <el-menu-item index="3">
                        <i class="el-icon-s-custom"></i>
                        <span slot="title">账号管理</span>
                    </el-menu-item>


                    <!-- <el-submenu>
                        <template slot="title">
                            <i class="el-icon-s-promotion"></i>
                            <span>物流管理</span>
                        </template>
                        <el-menu-item-group>

                            <el-menu-item index="4">已完成</el-menu-item>
                            <el-menu-item index="5">进行中</el-menu-item>
                        </el-menu-item-group>

                    </el-submenu> -->


                    <el-submenu index="100">
                        <template slot="title">
                            <i class="el-icon-s-ticket"></i>
                            <span>订单管理</span>
                        </template>
                        <el-menu-item-group>

                            <el-menu-item index="6">全部订单</el-menu-item>
                            <el-menu-item index="7">未付款订单</el-menu-item>
                            <el-menu-item index="8">未发货订单</el-menu-item>
                        </el-menu-item-group>

                    </el-submenu>

                </el-menu>
            </div>
            <div class="main">
                <div id="manageshop" v-show="active == 1">
                    <manageshop></manageshop>
                </div>

                <div id="manageserver" v-show="active == 2">
                    <managevenue></managevenue>
                </div>

                <div id="managedispatcher" v-show="active == 3">
                    <manageaccount></manageaccount>
                </div>


                <!-- <div id="wuliuended" v-show="active == 4">
                    <wuliuended></wuliuended>
                </div>

                <div id="wuliuunended" v-show="active == 5">
                    <wuliuunended></wuliuunended>
                </div> -->
                <div id="ordersended" v-show="active == 6">
                    <orderall></orderall>
                </div>
                <div id="orderunpaid" v-show="active == 7">
                    <orderunpaid></orderunpaid>
                </div>

                <div id="orderunsend" v-show="active == 8">
                    <orderunsend></orderunsend>
                </div>
            </div>
        </div>
    </div>
</template>

<script>
import manageshop from '@/components/ManageShop.vue'
import managevenue from '@/components/ManageVenue.vue'
import manageaccount from '@/components/ManageAccount.vue'
import orderall from '@/components/ManageOrder/AllOrders.vue'
import orderunpaid from '@/components/ManageOrder/Unpaid.vue'
import orderunsend from '@/components/ManageOrder/UnSend.vue'
export default {
    components: {
        manageshop: manageshop,
        managevenue: managevenue,
        manageaccount: manageaccount,
        orderall: orderall,
        orderunpaid: orderunpaid,
        orderunsend: orderunsend
    },
    data() {
        return {
            active: 1,
        }
    },
    methods: {
        handleselect(index) {
            this.active = index;
        }
    },
}
</script>

<style scoped>
.header {
    width: 100%;
    height: 10vh;
    /* text-align: center; */
    line-height: 10vh;
    font-size: 25px;
    font-weight: 800;
    background-color: #e3e3e3;
    /* padding-left: 100px; */
}

.body {
    width: 100%;
    height: 648px;
    display: flex;
    justify-content: space-around;
}

.liner {
    width: 15%;
    height: 100%;
    background-color: #545c64;
}

.main {
    width: 85%;
}
</style>