<template>
    <div>
        <div class="header">
            已完成订单
        </div>
        <div class="body">
            <el-table :data="tableData" style="width: 100%" class="table" border>
                <el-table-column prop="play_title" label="剧目" width="100" align="center">
                </el-table-column>
                <el-table-column prop="ticket_price" label="订单价格" width="80" align="center">
                </el-table-column>
                <el-table-column prop="fetch_ticket" label="取票方式" width="100" align="center">
                </el-table-column>
                <el-table-column prop="cons_name" label="订票姓名" width="100" align="center">
                </el-table-column>
                <el-table-column prop="cons_addre" label="收件地址" width="150" align="center">
                </el-table-column>
                <el-table-column prop="venue_size" label="剧场类型" width="120" align="center">
                </el-table-column>
                <el-table-column prop="disp_phone" label="座位号" width="120" align="center">
                </el-table-column>
                <el-table-column prop="ticket_date" label="演出时间" width="116" align="center" :formatter="(row)=>formatDate(row.ticket_date)">
                </el-table-column>
            </el-table>


        </div>
    </div>
</template>

<script>
export default {
    created() {
        this.getdata()
    },
    data() {
        return {
            tableData: [],
        }
    },
    methods: {
        getdata() {
            this.$axios.get("/api/user/used").then((res) => {
                console.log(res.data);
                if (res.data.status == 200) {
                    this.tableData = res.data.tabledata;
                }
            })
        },
        //生成显示的日期
        formatDate(timestamp) {
            const date = new Date(timestamp);
            return date.toISOString().split('T')[0];
        },
    }

}
</script>

<style scoped>
.header {
    width: 100%;
    height: 10%;
    text-align: center;
    line-height: 64px;
    font-size: 20px;
    font-weight: 800;
    border-bottom: 1px solid #e3e3e3;
}

.body {
    margin-left: 100px;
    width: 68%;
    margin: auto;
    margin-top: 60px;
}
</style>