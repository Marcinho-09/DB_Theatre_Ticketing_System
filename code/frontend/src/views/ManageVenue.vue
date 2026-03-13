<template>
    <div>
        <div class="header">
            剧场管理
        </div>
        <div class="body">
            <el-table :data="tableData" style="width: 89%" class="table">
                <el-table-column prop="venue_id" label="剧场编号" width="120" align="center">
                </el-table-column>
                <el-table-column prop="venue_type" label="剧场类型" width="200" align="center">
                </el-table-column>
                <el-table-column prop="sec_count" label="分区数量" width="130" align="center">
                </el-table-column>
                <el-table-column prop="seat_count" label="容纳人数" width="150" align="center">
                </el-table-column>
                <el-table-column prop="operate" label="操作" width="300" align="center">
                    <template slot-scope="scope">
                        <el-button size="small" type="primary" @click="showdia_chk(scope.row)">查看排期
                        </el-button>
                    </template>
                </el-table-column>
            </el-table>

            <div class="button-container">
                <el-button icon="el-icon-plus" size="small" type="success" @click="showdia_add()">添加剧场
                </el-button>
            </div>
            

            <el-dialog title="添加剧场" :visible.sync="dia_add" width="50%">
                <el-form ref="add_form" :model="add_form" label-width="120px" :rules="add_form_rules">
                    <el-form-item label="剧场编号：" prop="venue_id">
                        <el-input v-model="add_form.venue_id"></el-input>
                    </el-form-item>
                    <el-form-item label="剧场类型：" prop="venue_type">
                        <el-input v-model="add_form.venue_type"></el-input>
                    </el-form-item>
                    <el-form-item label="分区数量：" prop="sec_count">
                        <el-input v-model="add_form.sec_count"></el-input>
                    </el-form-item>
                    <el-form-item label="容纳人数：" prop="seat_count">
                        <el-input v-model="add_form.seat_count"></el-input>
                    </el-form-item>
                    <!-- <el-form-item label="所属店铺：" prop="fastfood_shop_name">
                        <el-select v-model="add_form.fastfood_shop_name" placeholder="请选择店铺区域">

                            <el-option v-for="(item, index)  in shop_range" :key="index" :label="item.shop_name"
                                :value="item.shop_name"></el-option>
                        </el-select>
                    </el-form-item> -->
                </el-form>
                <div style="text-align: center;">
                    <el-button type="primary" @click="addserver()">
                        添加
                    </el-button>
                </div>
            </el-dialog>

            <el-dialog title="查看排期" :visible.sync="dia_chk" width="800px" @open="checkschedule">
                <div class="calendar-container">
                    <div class="calendar-header">
                        <el-button icon="el-icon-arrow-left" @click="prevMonth"></el-button>
                        <span class="current-month">{{ currentMonth }}</span>
                        <el-button icon="el-icon-arrow-right" @click="nextMonth"></el-button>
                    </div>

                    <div class="calendar-weekdays">
                        <div v-for="day in weekdays" :key="day" class="weekday">{{ day }}</div>
                    </div>

                    <div class="calendar-grid">
                        <div
                            v-for="date in calendarDates"
                            :key="date.dateStr"
                            class="calendar-cell"
                            :class="{
                                'occupied': isDateOccupied(date.dateStr),
                                'current-month': date.isCurrentMonth
                            }"
                            @click="selectDate(date)"
                        >
                            <div class="date-number">{{ date.day }}</div>
                            <div v-if="isDateOccupied(date.dateStr)" class="occupied-badge"></div>
                        </div>
                    </div>
                </div>
            </el-dialog>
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
            dia_add: false,
            dia_chk: false,
            currentDate: new Date(),
            weekdays: ['日','一','二','三','四','五','六'],
            occupiedDates: [],
            calendarRange: {
                start: '',
                end: '',
            },
            add_form: {
                venue_id: '',
                venue_type: '',
                sec_count: '',
                seat_count: '',
            },
            want_delete: '',
            check_form: {
                venue_id: '',
            },
            add_form_rules: {
                venue_id: [{ required: true, message: '必填项', trigger: 'blur' }],
                venue_type: [{ required: true, message: '必填项', trigger: 'blur' }],
                sec_count: [{ required: true, message: '必填项', trigger: 'blur' }],
                seat_count: [{ required: true, message: '必填项', trigger: 'blur' }],
            },
            // 所属店铺的选择范围
            shop_range: [],
        }
    },
    computed: {
        currentMonth() {
            return this.currentDate.toLocaleDateString('zh-CN',{
                year: 'numeric',
                month: 'long'
            })
        },

        calendarDates() {
            const start = new Date(this.currentDate)
            start.setDate(1)
            const startDay = start.getDay()

            const end = new Date(this.currentDate)
            end.setMonth(end.getMonth() + 1)
            end.setDate(0)
            const endDate = end.getDate()

            const dates = []
            for (let day = 1; day <= endDate; day++) {
                const date = new Date(this.currentDate)
                date.setDate(day)
                dates.push({
                    day,
                    dateStr: date.toISOString().split('T')[0],
                    isCurrentMonth: true
                })
            }

            for (let i = 0; i < startDay; i++) {
                const date = new Date(start)
                date.setDate(date.getDate() - (startDay - i))
                dates.unshift({
                    day: date.getDate(),
                    dateStr: date.toISOString().split('T')[0],
                    isCurrentMonth: false
                })
            }

            while (dates.length % 7 !== 0) {
                const date = new Date(end)
                date.setDate(date.getDate() + (dates.length % 7))
                dates.push({
                day: date.getDate(),
                dateStr: date.toISOString().split('T')[0],
                isCurrentMonth: false
                })
            }

            return dates
        }
    },
    methods: {
        getdata() {
            this.$axios.get("/api/manager/venue").then((res) => {
                console.log(res.data);
                if (res.data.status == 200) {
                    this.tableData = res.data.tabledata;
                    // this.shop_range = res.data.shop_range;
                }
            })
        },
        showdia_add() {
            this.dia_add = true;
        },
        addserver() {
            this.$refs.add_form.validate(valid => {
                if (!valid)
                    return;
                else //验证通过再发送请求
                    this.$axios.post("/api/manager/venue", this.add_form).then((res) => {
                        console.log(res.data);
                        if (res.data.status == 200) {
                            this.$message({
                                message: "添加成功",
                                type: "success"
                            })
                            this.dia_add = false;
                            this.getdata();
                        } else {
                            this.$message({
                                message: res.data.msg,
                                type: "error"
                            })
                        }
                    })
            })


        },
        showdia_chk(row) {
            this.check_form.venue_id = row.venue_id;
            this.dia_chk = true;
        },
        checkschedule() {
            // headers = {"Content-Type":"application/json"};
            this.$axios.post("/api/manager/schedule",this.check_form).then(res =>{
                this.occupiedDates = res.data.occupied_dates.map(date => date.split('T')[0]);
                this.calendarRange = res.data.calendar_range;
                this.currentDate = new Date(this.calendarRange.start)
            })
            .catch (error => {
                console.error('排期数据获取失败:',error);
                });
        },
        
        isDateOccupied(dateStr) {
            return this.occupiedDates.includes(dateStr)
        },

        prevMonth() {
            this.currentDate = new Date(
                this.currentDate.getFullYear(),
                this.currentDate.getMonth() - 1
            )
        },

        nextMonth() {
            this.currentDate = new Date(
                this.currentDate.getFullYear(),
                this.currentDate.getMonth() + 1
            )
        },

        selectDate(date) {
            if (!date.isCurrentMonth) return
            this.$emit('select', date.dateStr)
        },

        showCalendar() {
            this.dia_chk = true
        }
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

    width: 80%;
    margin: auto;
    margin-top: 30px;
}

.button-container {
    text-align: center;
    margin-top: 20px;
}

.calendar-container {
  padding: 20px;
}

.calendar-header {
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 20px;
}

.current-month {
  margin: 0 18px;
  font-size: 20px;
  font-weight: bold;
}

.calendar-weekdays {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 5px;
  margin-bottom: 10px;
}

.weekday {
  text-align: center;
  padding: 8px;
  background: #f5f5f5;
  border-radius: 4px;
}

.calendar-grid {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 5px;
}

.calendar-cell {
  position: relative;
  /* aspect-ratio: 1; */
  margin: 0 18px;
  width: 60px;
  height: 60px;
  border: 1px solid #ebeef5;
  border-radius: 4px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.3s;
}

.calendar-cell:hover {
  background-color: #f5f7fa;
  transform: scale(1.05);
  z-index: 1;
}

.calendar-cell.current-month {
  background-color: #fff;
}

.calendar-cell:not(.current-month) {
  background-color: #fafafa;
  color: #c0c4cc;
}

.occupied {
  border-width: 2px;
  background-color: #8787f1;
  border-color: #1c03f8;
}

.occupied-badge {
  position: absolute;
  /* bottom: 2px;
  right: 2px;
  width: 6px;
  height: 6px; */
  background: #f56c6c;
  border-radius: 50%;
}

</style>