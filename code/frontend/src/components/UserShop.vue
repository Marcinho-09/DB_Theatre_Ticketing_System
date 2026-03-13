<template>
    <div>
        <div class="header">
            点击选购
        </div>
        <div class="body">
            <!-- 修改为滑动卡片布局 -->
            <div class="scroll-wrapper">
                <div class="scroll-content">
                    <div 
                        v-for="(item, index) in tableData" 
                        :key="index" 
                        class="performance-card"
                    >
                        <!-- <div class="poster-image">
                            <img :src="require('@/assets/tm.jpg')" alt="剧目海报" style="width: 180px">
                        </div> -->
                        <img :src="require(`@/assets/${item.play_id}.jpg`)" class="poster-image" alt="剧目海报" style="width: 180px">

                        <div class="info">
                            <h4>{{ item.title }}</h4>
                            <div class="meta">
                                <span class="type">{{ item.play_type }}  |</span>
                                <span class="language">{{ item.language }}</span>
                            </div>
                            <div class="date">{{ formatDate(item.start_d) }} 至 {{ formatDate(item.end_d) }}</div>
                            <el-button 
                                type="success" 
                                size="small" 
                                @click="showdia(item); fetchPlayDates(item);"
                                style="margin-top: 10px"
                            >
                                立即购票
                            </el-button>
                        </div>
                    </div>
                </div>
            </div>
            <!--
            <el-table :data="tableData" style="width: 100%" class="table" border>
                <el-table-column prop="shop_name" label="剧目名称" width="200" align="center">
                </el-table-column>
                <el-table-column prop="shop_name" label="剧目类型" width="150" align="center">
                </el-table-column>
                <el-table-column prop="shop_name" label="演出语言" width="150" align="center">
                </el-table-column>
                <el-table-column prop="price" label="日期" width="200" align="center">
                </el-table-column>
                
                <el-table-column prop="operate" label="操作" width="208" align="center">
                    <template slot-scope="scope">
                        <el-button icon="el-icon-plus" size="small" type="success" @click="showdia(scope.row)">购票
                        </el-button>
                    </template>
                </el-table-column>
            </el-table>
-->
            <el-dialog title="订单创建" :visible.sync="dialog" class="dialog" width="80%" style="margin-left: 27%;" align="center">
                <el-row :gutter="20">
                    <el-col :span="20">
                        <el-form ref="form" :model="form" label-width="100px">
                            <el-form-item label="剧目名称：">
                                <span>{{ form.title }}</span>
                            </el-form-item>
                            <el-form-item label="剧场类型：">
                                <span>{{ form.venue_size }}</span>
                            </el-form-item>

                            <el-form-item label="场次选择：">
                                <div class="date-picker-container">
                                    <!-- 日期选择表格 -->
                                    <div class="calendar-grid">
                                    <!-- 星期标题 -->
                                    <!-- <div v-for="day in ['日', '一', '二', '三', '四', '五', '六']" 
                                        :key="day" class="day-header">
                                        {{ day }}
                                    </div>
                                     -->
                                    <!-- 日期格子 -->
                                    <div v-for="(date_ele, index) in dateRange" 
                                        :key="index"
                                        class="day-cell"
                                        :class="{
                                            'selected': date_ele === form.ticket_date,
                                            'disabled': !date_ele
                                        }"
                                        @click="selectDate(date_ele)">
                                        <span v-if="date_ele">{{ formatDate(date_ele) }}</span>
                                    </div>
                                    </div>
                                    
                                    <!-- 选中的日期显示 -->
                                    <div v-if="form.ticket_date" class="selected-date-display">
                                    已选日期: {{ formatDisplayDate(form.ticket_date) }}
                                    </div>
                                </div>
                                <!-- <el-select v-model="form.ticket_date" placeholder="请选择观演时间" class="multi-column-select">
                                    <el-option
                                    v-for="date in generateDates(form.start_d, form.end_d)"
                                    :value="date" :label="date">
                                    <div class="date-option">
                                        <span class="date-cell">{{ date }}</span>
                                    </div>
                                    </el-option>
                                    <el-option  label="2025-01-10" value="2025-01-10"></el-option>
                                    <el-option label="2025-01-11" value="2025-01-11"></el-option> -->
                                    <!-- <el-option label="3" value="3"></el-option> 
                                    <el-option label="4" value="4"></el-option>
                                    <el-option label="5" value="5"></el-option>
                                    <el-option label="6" value="6"></el-option>
                                </el-select> -->
                                
                                <!--<el-input v-model="form.order_money"></el-input>-->
                            </el-form-item>

                            <el-form-item label="票价选择：">
                                <el-select v-model="form.ticket_price" placeholder="请选择票价档位">
                                    <el-option label="1080" value="1080"></el-option>
                                    <el-option label="880" value="880"></el-option>
                                    <el-option label="680" value="680"></el-option> 
                                    <el-option label="480" value="480"></el-option>
                                </el-select>
                                
                            </el-form-item>

                            <el-form-item label="取票方式："> 
                                <el-select v-model="form.fetch_ticket" placeholder="请选择取票方式">
                                    <el-option label="自助取票" value="自助取票"></el-option>
                                    <el-option label="快递派送" value="快递派送"></el-option>
                                </el-select>
                            </el-form-item>

                            <el-form-item label="客户姓名：">
                                <el-input style="width: 100%" v-model="form.cons_name"></el-input>
                            </el-form-item>

                            <el-form-item label="收件地址：">
                                <el-input style="width: 100%" v-model="form.cons_addre"></el-input>
                            </el-form-item>

                        </el-form>
                        <div style="text-align: center;">
                            <el-button type="primary" @click="add">
                                提交
                            </el-button>
                        </div>
                    </el-col>
                    <!-- <el-col :span="8" :ref="form">
                        <div class="image-preview">
                            <img :src="playImage" alt="剧目海报" class="poster-image">
                            
                            <div v-else class="image-placeholder">
                            <i class="el-icon-picture-outline"></i>
                            <p>暂无海报</p>
                            </div>
                        </div>
                    </el-col> -->
                </el-row>
            </el-dialog>
        </div>
    </div>
</template>

<script>
export default {
    created() {
        this.getdata();
    },
    data() {
        return {
            dateOptions: [],
            tableData: [],
            dialog: false,
            dateRange: [],
            playDates: {},
            form: {
                title: '',
                play_id: '',
                order_time: '',
                order_money: '', // time
                fetch_ticket: '',
                cons_name: '',
                cons_addre: '',
                start_d: '',
                end_d: '',
                venue_size: '',
                ticket_date: '',
            },
            date_form: {
                play_id: '',
            }
        }
    },
    // mounted() {
    //     if (this.play_id) {
    //         this.fetchPlayDates();
    //     }
    // },

    methods: {
        async fetchPlayDates(item) {
            this.playDates = {};
            this.dateRange = [];
            this.form.ticket_date = "";
            this.date_form.play_id = item.play_id;
            this.$axios.post("/api/play/dates", this.date_form).then((res) => {
                console.log(res.data);
                console.log(res.status);
                if (res.status == 200) {
                    this.playDates = res.data;
                    this.generateDateRange();
                }
            })
            //     this.playDates = response.data;
            //     this.generateDateRange();
            // } catch (error){
            //     console.error("获取日期范围失败",error)
            //     this.$message.error("无法获取演出信息");
            // }
        },
        playImage() {
            this.$refs.play_id = row.play_id;
            // 确保 play_id 存在且不为空
            if (!this.$refs.play_id) {
                return null;
            }
            
            try {
            // 尝试加载对应图片
            return require(`@/assets/${this.$refs.play_id}.jpg`);
            } catch (error) {
            console.error(`找不到剧目海报: ${this.$refs.play_id}.jpg`);
            return null;
            }
        },
        generateDateRange() {
            // if (!this.playDates.start_date || this.playDates.end_date) return;
            console.log("test");
            this.dateRange = [];
            const startDate = new Date(this.playDates.start_date);
            const endDate = new Date(this.playDates.end_date);
            console.log(this.startDate);

            const dates = [];
      
            // 计算日期范围内的所有日期
            const current = new Date(startDate);
            while (current <= endDate) {
                dates.push(current.toISOString().split('T')[0]);
                current.setDate(current.getDate() + 1);
            }
            
            // 确保从周日开始（前端显示需要）
            const firstDay = new Date(dates[0]).getDay();
            for (let i = 0; i < firstDay; i++) {
                this.dateRange.push('');
            }
            
            // 添加有效日期
            this.dateRange = [...this.dateRange, ...dates];
            console.log("daterange:",this.dateRange);
        },
        selectDate(date) {
            console.log("date", this.date);
            if (!date) return;
            this.form.ticket_date = date;
        },

        // 点击外部关闭选项
        handleClickOutside(e) {
        if (!this.$el.contains(e.target)) {
            this.showOptions = false
        }
        },

        //生成显示的日期
        formatDate(timestamp) {
            // const date = new Date(timestamp);
            // return date.toISOString().split('T')[0];
            const date = new Date(timestamp);
  
            // 获取月份（0-11），需要+1并格式化为两位数
            const month = String(date.getMonth() + 1).padStart(2, '0');
            
            // 获取日期（1-31），格式化为两位数
            const day = String(date.getDate()).padStart(2, '0');
            
            return `${month}-${day}`;
        },

        formatDisplayDate(dateStr) {
            const date = new Date(dateStr);
            return `${date.getMonth()+1}-${date.getDate()}`;
        },

        getdata() {
            this.$axios.get("/api/user/shop").then((res) => {
                console.log(res.data);
                if (res.data.status == 200) {
                    this.tableData = res.data.tabledata;
                    
                }
            })
        },
        showdia(row) {
            this.form.title = row.title;
            this.form.order_money = row.price;
            this.form.start_d = row.start_d;
            this.form.end_d = row.end_d;
            this.dialog = true;
        },
        add() {
            this.$axios.post("/api/user/addorder", this.form).then((res) => {
                console.log(res.data);
                if (res.data.status == 200) {
                    this.$message({
                        message: "成功下单",
                        type: "success"
                    })
                    this.dialog = false;
                    this.getdata();
                }
            })
        }
    }
}
</script>

<style scoped>

.scroll-wrapper {
    overflow-x: auto;
    padding-bottom: 15px;
    margin: 10px 0;
    height: 500px;
    width: 900px;
}

.scroll-content {
    display: flex;
    gap: 20px;
    padding: 0 30px;
    width: max-content;
}

.performance-card {
    flex: 0 0 290px;
    height: 420px;
    background: #fff;
    border-radius: 8px;
    margin-top: 10px;
    box-shadow: 0 2px 12px rgba(0,0,0,0.1);
    overflow: hidden;
    transition: transform 0.3s;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
}

.performance-card:hover {
    transform: translateY(-5px);
}


.info {
    padding: 15px;
    text-align: center;
}

.meta {
    margin: 10px 0;
    display: flex;
    justify-content: center;
    gap: 8px;
}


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
    width: 62%;
    margin: auto;
    margin-top: 30px;
    scrollbar-width: none;
}

.table {
    margin-left: 120px;
}

.dialog {
    width: 800px; 
    max-height: 90vh;
    overflow-y: auto;
    scrollbar-width: none;
}

.image-preview {
  height: 100%;
  padding: 20px;
  border-left: 1px solid #ebeef5;
  text-align: center;
  overflow: hidden;
}

.poster-image {
  max-width: 100%;
  max-height: 400px;
  border-radius: 4px;
  box-shadow: 0 2px 12px 0 rgba(0,0,0,.1);
  object-position: center;
  margin-top: 10px;
}

.image-placeholder {
  height: 300px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  background: #f5f7fa;
  border-radius: 4px;
  color: #909399;
}

.image-placeholder i {
  font-size: 60px;
  margin-bottom: 10px;
}

/* 修正后的样式 */
.multi-column-select {
  /* 下拉面板宽度 */
  width: 100% !important; 
}

/* 选项列表多列布局 */
::v-deep .multi-column-select .el-select-dropdown__list {
  display: grid !important;
  grid-template-columns: repeat(3, 1fr); /* 3列 */
  grid-auto-rows: 10px; /* 固定行高 */
  gap: 2px;
  padding: 2px !important;
}

/* 选项项样式 */
::v-deep .multi-column-select .el-select-dropdown__item {
  display: flex !important;
  align-items: center;
  justify-content: center;
  margin: 0 !important;
  padding: 0 8px;
  height: 100% !important;
  line-height: normal !important;
  border: 1px solid #ebeef5;
  border-radius: 4px;
}

/* 悬停效果 */
::v-deep .multi-column-select .el-select-dropdown__item:hover {
  background-color: #f5f7fa;
}

.date-picker-container {
  max-width: 800px;
  margin: 20px auto;
  padding: 20px;
  border: 1px solid #ebeef5;
  border-radius: 4px;
}

.date-inputs {
  display: flex;
  gap: 20px;
  margin-bottom: 20px;
}

.custom-select {
  position: relative;
  width: 200px;
}

.selected-option {
  padding: 10px;
  border: 1px solid #dcdfe6;
  border-radius: 4px;
  cursor: pointer;
  transition: border-color 0.3s;
}

.selected-option:hover {
  border-color: #409eff;
}

.options-list {
  position: absolute;
  width: 100%;
  max-height: 200px;
  overflow-y: auto;
  margin-top: 5px;
  border: 1px solid #ebeef5;
  border-radius: 4px;
  box-shadow: 0 2px 12px rgba(0,0,0,0.1);
  z-index: 1000;
  background: white;
}

.option-item {
  padding: 10px;
  cursor: pointer;
  transition: background 0.3s;
}

.option-item:hover {
  background-color: #f5f7fa;
}

.selected-display {
  margin-top: 20px;
  padding: 10px;
  background-color: #f0f9eb;
  border-radius: 4px;
  color: #67c23a;
}

.fade-enter-active, .fade-leave-active {
  transition: opacity 0.3s;
}
.fade-enter, .fade-leave-to {
  opacity: 0;
}
.date-picker-container {
  max-width: 600px;
  margin-top: 15px;
}

.calendar-grid {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 8px;
  margin-bottom: 15px;
}

.day-header {
  text-align: center;
  padding: 10px 0;
  font-weight: bold;
  background-color: #f5f7fa;
  border-radius: 4px;
}

.day-cell {
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1px solid #dcdfe6;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.2s;
}

.day-cell:hover {
  background-color: #ecf5ff;
  transform: scale(1.05);
}

.day-cell.selected {
  background-color: #409eff;
  color: white;
  font-weight: bold;
  border-color: #409eff;
}

.day-cell.disabled {
  background-color: #f5f7fa;
  color: #c0c4cc;
  cursor: not-allowed;
  transform: none;
}

.selected-date-display {
  padding: 10px;
  background-color: #f0f9eb;
  border: 1px solid #e1f3d8;
  border-radius: 4px;
  color: #67c23a;
  font-weight: bold;
}

</style>
